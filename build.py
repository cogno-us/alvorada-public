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
import json, hashlib
from collections import Counter
vocab=yaml.safe_load((root/'taxonomy.yaml').read_text())
# Case information links filter the list by these.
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
    html=subprocess.run(['pandoc','-f','gfm-raw_html-tex_math_dollars','-t','html5','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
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
    return ''.join(f'<a class="chip" href="cases.html?{urlencode({k:v})}">{esc(v)}</a>' for v in m[k])

def profile(m):
    pairs=[(label,'<div class="chips">'+facet_links(m,k)+'</div>') for k,label in facets.items() if k!='year']
    pairs.extend((label,when(m[field])) for label,field in [('Event start','event_start'),('Evidence through','evidence_through'),('Last reviewed','last_reviewed'),('Last revised','last_revised')])
    for target,rel in related[m['id']].items():
        pairs.append((rel,f'<a href="{target}.html">{target} · {by_id[target]["title"]}</a>'))
    if m.get('book_references'):
        pairs.append(('Book', ' · '.join(map(esc,m['book_references']))))
    return '<section class="info"><h2 id="case-information">Case information</h2><dl>'+''.join(f'<dt>{l}</dt><dd>{v}</dd>' for l,v in pairs)+'</dl></section>'

# If any event is known only to a month, use IDs to break ties within that month.
partial={m['event_start'] for m in records if len(m['event_start'])==7}
pages={}
rows=[]
for m in records:
    key=m['id']
    filename=key+'.html'
    kind=esc(m['type'][0])
    day=when(m['evidence_through'])
    excerpt=re.sub(r'\[\d+(?:, \d+)*\]','',m['summary']).strip()
    data={k:m[k] for k in facets}
    event=m['event_start']
    data.update(id=key,start=event[:7] if event[:7] in partial else event,updated=m['last_revised'],text=m['title']+' '+m['search']+' '+m['subtitle'])
    rows.append((data['start'],f"""<article class="entry" data-record="{esc(json.dumps(data,ensure_ascii=False))}">
    <div><h2><a href="{filename}">{m['title']}</a></h2><p class="note">{when(m['event_start'][:7])}<br>{kind}<br>{esc(m['sectors'][0])}</p></div>
    <p>{excerpt}</p><div class="chips">{facet_links(m,'topics')}</div></article>"""))
    content=f"""<article class="report page">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a class="case-path" href="cases.html">Cases</a></li><li><span aria-current="page">{key}</span></li></ol></nav>
    <h1>{m['title']}</h1><p class="deck">{m['subtitle']}</p>
    <p class="meta">Evidence through {day}. Revised {when(m['last_revised'])}, v{m['version']}.</p>
    <div class="columns"><div class="column"><div class="story">{m['body']}</div>
    <a class="back prev" href="cases.html">All cases</a></div>
    <aside class="side" aria-label="About this case">{profile(m)}<button type="button" onclick="window.print()">Print or save as PDF</button></aside></div></article>"""
    pages[filename]=(m['title'],m['subtitle'],content)

# Newest event first. Equal dates keep the order of their IDs.
rows=[row for _,row in sorted(rows,key=lambda r:r[0],reverse=True)]
intro="Documented accounts of AI in use, with timelines, evidence and original sources."
counts=Counter(v for m in records for v in m['topics'])
topics=''.join(f'<a class="chip" href="cases.html?{urlencode(dict(topics=v))}"><span>{esc(v)}</span> <span>{n}</span></a>' for v,n in sorted(counts.items(),key=lambda x:(-x[1],x[0])))
registry=f"""<div class="directory page"><h1>Cases</h1><p class="deck">{intro}</p>
<div class="intro"><div class="find"><label for="find">Search all {len(rows)} cases</label><input type="search" id="find" placeholder="Try verification, legal or Anthropic">
<output for="find" aria-live="polite">{len(rows)} cases, newest event first</output><nav class="chips" id="topics" aria-label="Filter by governance topic">{topics}</nav><div class="chips chosen"></div></div></div>
<div id="entries">{''.join(rows)}</div>
<p id="empty" hidden>No cases match. Try fewer or different words.</p></div>"""
js=(docs/'registry.js').read_text()
pages['cases.html']=('Cases',intro,registry+'<script src="registry.js" defer></script>')
for name,(title,description,content) in pages.items():
    if name!='cases.html':
        content+='<script src="registry.js" defer></script>'
    (docs/name).write_text(layout.substitute(title=title,description=description,content=content,current='page' if name=='cases.html' else 'location'))

# The homepage shows the three newest cases.
newest=sorted(records,key=lambda m:m['event_start'],reverse=True)[:3]
cells=''.join(f'<div><p class="note">{when(m["event_start"][:7])}</p><h3><a href="{m["id"]}.html">{m["title"]}</a></h3><p>{m["subtitle"]}</p></div>\n' for m in newest)
home=docs/'index.html'
home.write_text(re.sub(r'(<!-- newest cases.*?-->\n).*?(<!-- end -->)',lambda x:x[1]+'<div class="cells">\n'+cells+'</div>\n'+x[2],home.read_text(),flags=re.S))

# Every page gets an icon, and every page that search engines may list gets an address and a link preview.
site='https://alvorada-ai.org/'
listed=[]
for path in sorted(docs.glob('*.html')):
    page=re.sub(r'<!-- shared -->.*?<!-- end shared -->\n','',path.read_text(),flags=re.S)
    lines=['<link rel="icon" href="/icon.svg" type="image/svg+xml">','<link rel="apple-touch-icon" href="/icon.png">']
    if 'content="noindex"' not in page:
        url=site+('' if path.name=='index.html' else path.name)
        listed.append(url)
        title=re.search('<title>(.*?)</title>',page)[1]
        about=re.search('<meta name="description" content="(.*?)">',page)[1]
        kind='website' if path.name=='index.html' else 'article'
        lines+=[f'<link rel="canonical" href="{url}">','<meta property="og:site_name" content="Alvorada">',f'<meta property="og:type" content="{kind}">',f'<meta property="og:url" content="{url}">',f'<meta property="og:title" content="{title.removesuffix(" | Alvorada")}">',f'<meta property="og:description" content="{about}">',f'<meta property="og:image" content="{site}preview.png">','<meta property="og:image:width" content="1200">','<meta property="og:image:height" content="630">','<meta property="og:image:alt" content="Alvorada, a research program on AI and institutional power">','<meta name="twitter:card" content="summary_large_image">']
    path.write_text(page.replace('<link rel="stylesheet"','<!-- shared -->'+'\n'.join(lines)+'<!-- end shared -->\n<link rel="stylesheet"',1))
(docs/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url}</loc></url>\n' for url in listed)+'</urlset>\n')

# Put a fingerprint of each shared file in its links, so a browser never pairs a new page with an old stylesheet.
def stamp(html):
    for name in ('site.css','registry.js'):
        mark=hashlib.sha256((docs/name).read_bytes()).hexdigest()[:8]
        html=re.sub(rf'((?:href|src)="/?{re.escape(name)})(?:\?v=\w+)?"',rf'\1?v={mark}"',html)
    return html
for path in docs.glob('*.html'):
    page=path.read_text()
    if stamp(page)!=page:path.write_text(stamp(page))

if '--preview' in sys.argv:
    # The offline file shares the same views and query logic as the separate pages.
    sections=''
    for name,(_,_,content) in pages.items():
        if name=='cases.html':continue
        content=re.sub(r'<(h[23]) id="([^"]+)">', r'<\1 class="\2">',content)
        sections+=f'<section id="{name}">{content}</section>'
    html=layout.substitute(title='Cases',description=intro,current='page',content='<section id="cases.html">'+registry+'</section>'+sections)
    for css in ['site']:
        html=html.replace(f'<link rel="stylesheet" href="{css}.css">','<style>'+(docs/(css+'.css')).read_text()+'</style>')
    # Hash links switch views in this file, so the skip link is left out.
    html=html.replace('<a class="skip" href="#main">Skip to content</a>\n','')
    html=re.sub(r'href="(cases|AC-\d+)\.html',r'href="#\1.html',html)
    html=re.sub(r'href="(\./|[a-z]+\.html)"',r'href="https://alvorada-ai.org/\1"',html)
    html=html.replace('</head>','<noscript><style>.controls,.tools button{display:none}</style></noscript></head>')
    html=html.replace('</body>','<script>'+js+'</script></body>')
    (root/'Alvorada_Registry_Preview.html').write_text(html)
