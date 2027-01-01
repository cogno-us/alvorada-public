"""Build the registry and case pages. Pass --preview for an offline review copy."""
import re, subprocess, sys
from html import escape as esc
from pathlib import Path
from string import Template
import yaml

root = Path(__file__).resolve().parent
docs = root / "docs"
layout = Template((root/"templates/case.html").read_text())
from datetime import date
from urllib.parse import urlencode
import json
vocab=yaml.safe_load((root/'taxonomy.yaml').read_text())
facets=dict(type="Case type",sectors="Sector",applications="Application",topics="Governance topic",organizations="Organization",technologies="Technology",geography="Geography",evidence="Evidence basis",year="Event year",status="Case status")

def when(iso):
    iso=str(iso)
    d=date.fromisoformat(iso+'-01' if len(iso)==7 else iso)
    return (f"{d.day} " if len(iso)>7 else "")+d.strftime("%B %Y")

def check(m):
    for key in ('event_start','evidence_through','last_reviewed','last_revised'):
        m[key]=str(m[key])
        when(m[key])
    if not m['event_start']<=m['evidence_through']<=m['last_reviewed'] or m['last_revised']>m['last_reviewed']:
        raise ValueError("Check date order")
    m['year']=[m['event_start'][:4]]
    for key in facets:
        vs=[m[key]] if key in ('type','status') else m[key]
        if not isinstance(vs,list) or not vs or len(vs)!=len(set(vs)):
            raise ValueError(f'Expected distinct values for {key}')
        for v in vs:
            if not isinstance(v,str) or not v.strip() or (key in vocab and v not in vocab[key]):
                raise ValueError(f'Invalid {key}: {v}')
        m[key]=vs
    for key in ('title','subtitle','version'):
        m[key]=esc(str(m[key]))

def read_case(path):
    _, front, body = path.read_text().split("---\n",2)
    m = yaml.safe_load(front)
    if not re.fullmatch(r'AC-\d{4,}', path.stem) or m['id'] != path.stem:
        raise ValueError(f"Check ID in {path}")
    try: check(m)
    except (KeyError, ValueError) as error: raise ValueError(f'{path}: {error}') from error
    m['search']=body.split('## References')[0]
    parts = re.split(r'^## ',body,flags=re.M)[1:]
    headings = [part.splitlines()[0].split(' / ')[0] for part in parts]
    needed=['Executive summary','Background','Chronology','Evidence','References','Revision history']
    if [h for h in headings if h in needed] != needed:
        raise ValueError(f"Missing or out-of-order section in {path}")
    m['summary']=esc(parts[0].split('\n',1)[1].strip().split('\n\n')[0])
    refs=parts[headings.index('References')]
    n=len(re.findall(r'^\d+\. ',refs,re.M))
    def citation(match):
        ids=match[1].split(', ')
        if any(not 1<=int(i)<=n for i in ids):raise ValueError(f"Check citation in {path}")
        return '<sup>'+','.join(f'<a href="#ref-{i}" aria-label="Reference {i}">{i}</a>' for i in ids)+'</sup>'
    html=subprocess.run(['pandoc','-f','gfm-raw_html','-t','html5','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
    html=re.sub(r'\[(\d+(?:, \d+)*)\]',citation,html)
    html=re.sub(r'<h2([^>]*)>([^<]+?) / ',r'<h2\1><span>\2</span>',html)
    tmp,links=html.split('id="references">',1)
    for i in range(1,n+1):links=links.replace('<li>',f'<li id="ref-{i}">',1)
    html=tmp+'id="references">'+links
    html=html.replace('<h2 id="references">','</div><div class="notes"><h2 id="references">')
    m['body']=html.replace('id="ref-',f'id="{path.stem}-ref-').replace('href="#ref-',f'href="#{path.stem}-ref-')
    return m

records=[read_case(p) for p in sorted((root/'cases').glob('*.md'))]
by_id={m['id']:m for m in records}
if not records: raise ValueError('No records')
related={key:{} for key in by_id}
for m in records:
    key=m['id']
    for edge in m.get('related_cases',[]):
        target,rel=edge['id'],edge['relationship']
        if target==key or target not in by_id or rel not in vocab['relationships']:
            raise ValueError(f'Invalid relationship on {key}')
        related[key][target]=rel
        related[target][key]={'Follow-up':'Precedent','Precedent':'Follow-up'}.get(rel,rel)

def facet_links(m,k):
    return ' · '.join(f'<a href="cases.html?{urlencode({k:v})}">{esc(v)}</a>' for v in m[k])

def profile(m):
    pairs=[(label,facet_links(m,k)) for k,label in facets.items() if k!='year']
    pairs.extend((label,when(m[field])) for label,field in [('Event start','event_start'),('Evidence through','evidence_through'),('Last reviewed','last_reviewed'),('Last revised','last_revised')])
    for target,rel in related[m['id']].items():
        pairs.append((rel,f'<a href="{target}.html">{target} · {by_id[target]["title"]}</a>'))
    if m.get('book_references'):
        pairs.append(('Book', ' · '.join(map(esc,m['book_references']))))
    return '<aside class="info"><h2 id="case-information">Case information</h2><dl>'+''.join(f'<dt>{l}</dt><dd>{v}</dd>' for l,v in pairs)+'</dl></aside>'

def contents(m):
    links=[]
    for anchor,heading in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',m['body']):
        if anchor=='executive-summary':continue  # It follows the list directly.
        label=re.match(r'<span>(.*?)</span>',heading)
        links.append((anchor,label[1] if label else heading))
    links.append(('case-information','Case information'))
    return '<nav class="contents" aria-labelledby="contents-title"><h2 id="contents-title">On this page</h2><ul>'+''.join(f'<li><a href="#{a}">{l}</a></li>' for a,l in links)+'</ul></nav>'

# If any event is known only to a month, use IDs to break ties within that month.
partial={m['event_start'] for m in records if len(m['event_start'])==7}
pages={}
rows=[]
for m in records:
    key=m['id']
    filename=key+'.html'
    kind=esc(m['type'][0])
    day=when(m['evidence_through'])
    org=esc(m['organizations'][0])
    if len(m['organizations'])>1:org+=f" +{len(m['organizations'])-1}"
    excerpt=re.sub(r'\[\d+(?:, \d+)*\]','',m['summary']).strip()
    data={k:m[k] for k in facets}
    event=m['event_start']
    data.update(id=key,start=event[:7] if event[:7] in partial else event,updated=m['last_revised'],text=m['title']+' '+m['search']+' '+m['subtitle'])
    rows.append(f"""<article class="entry" data-record="{esc(json.dumps(data,ensure_ascii=False))}">
    <div class="number">{key}<small>{kind}</small><small>{when(m['event_start'])}</small></div>
    <div><h2><a href="{filename}">{m['title']}</a></h2><p>{excerpt}</p>
    <div class="subjects">{facet_links(m,'topics')}</div>
    <a class="read" href="{filename}">Read case <span aria-hidden="true">→</span></a></div>
    <div class="dates">{org}<small>Evidence through {day}</small><small>{esc(m['status'][0])}</small></div></article>""")
    content=f"""<article class="report">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a class="case-path" href="cases.html">Cases</a></li><li><span aria-current="page">{key}</span></li></ol></nav>
    <div class="tools"><button onclick="window.print()">Print / Save PDF</button></div>
    <div class="eyebrow">{key} &nbsp; · &nbsp; {kind} &nbsp; · &nbsp; {esc(m['sectors'][0])}</div>
    <h1>{m['title']}</h1><p class="deck">{m['subtitle']}</p>
    <div class="meta">Evidence through {day} &nbsp; · &nbsp; Revised {when(m['last_revised'])} &nbsp; · &nbsp; v{m['version']}</div>
    {contents(m)}
    <div class="story">{m['body']}</div>{profile(m)}
    <a class="read back" href="cases.html">← All cases</a></article>"""
    pages[filename]=(m['title'],excerpt,content)

def select(k):
    values=sorted({v for m in records for v in m[k]},reverse=k=='year')
    options=''.join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in values)
    return f'<label>{facets[k]}<select data-key="{k}"><option value="">All</option>{options}</select></label>'
main=['topics','type','sectors']
fields=[select(k) for k in main+[k for k in facets if k not in main]]
intro="Documented accounts of AI in use, with timelines, evidence and original sources."
registry=f"""<div class="directory"><h1>Case registry</h1><p class="deck">{intro}</p>
<div class="controls">
<div class="find"><input type="search" aria-label="Search cases" placeholder="Search cases, organizations or keywords">
<label>Sort by <select id="sort"><option value="id">Case ID</option><option value="updated">Recently revised</option><option value="start">Newest event</option><option value="oldest">Oldest event</option></select></label></div>
<div class="facets">{''.join(fields[:3])}</div>
<details><summary>More filters</summary><div class="facets extra">{''.join(fields[3:])}</div></details>
<div class="results"><output aria-live="polite">{len(rows)} cases</output><button id="clear" type="button">Clear all</button></div>
<div class="chosen"></div></div>
<div id="entries">{''.join(rows)}</div>
<p id="empty" hidden>No cases match this combination. <button type="button">Clear filters</button></p></div>"""
js=(docs/'registry.js').read_text()
pages['cases.html']=('Case registry',intro,registry+'<script src="registry.js" defer></script>')
for name,(title,description,content) in pages.items():
    if name!='cases.html':
        content+='<script src="registry.js" defer></script>'
    (docs/name).write_text(layout.substitute(title=title,description=description,content=content,current='page' if name=='cases.html' else 'location'))
sitemap=docs/'sitemap.xml'
xml=re.sub(r'<url><loc>https://alvorada-ai\.org/(?:cases|AC-\d+)\.html</loc></url>','',sitemap.read_text())
urls=''.join(f'<url><loc>https://alvorada-ai.org/{name}</loc></url>' for name in pages)
sitemap.write_text(xml.replace('</urlset>',urls+'</urlset>'))

if '--preview' in sys.argv:
    # The offline file shares the same views and query logic as the separate pages.
    sections=''
    for name,(_,_,content) in pages.items():
        if name=='cases.html':continue
        content=re.sub(r'<(h[23]) id="([^"]+)">', r'<\1 class="\2">',content)
        sections+=f'<section id="{name}">{content}</section>'
    html=layout.substitute(title='Case registry',description=intro,current='page',content='<section id="cases.html">'+registry+'</section>'+sections)
    for css in ['homepage','cases','nav']:
        html=html.replace(f'<link rel="stylesheet" href="{css}.css">','<style>'+(docs/(css+'.css')).read_text()+'</style>')
    html=html.replace('<script src="nav.js"></script>','<script>'+(docs/'nav.js').read_text()+'</script>')
    # Hash links switch views in this file, so the skip link and section lists are left out.
    html=re.sub(r'<nav class="contents".*?</nav>','',html)
    html=html.replace('<a class="skip" href="#main">Skip to content</a>\n','')
    html=re.sub(r'href="(cases|AC-\d+)\.html',r'href="#\1.html',html)
    html=re.sub(r'href="(\./|[a-z]+\.html)"',r'href="https://alvorada-ai.org/\1"',html)
    html=html.replace('</head>','<noscript><style>.controls,.tools button{display:none}</style></noscript></head>')
    html=html.replace('</body>','<script>'+js+'</script></body>')
    (root/'Alvorada_Registry_Preview.html').write_text(html)
