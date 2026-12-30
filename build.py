"""Run python3 build.py at the repository root. Standard library only."""
from pathlib import Path
import json, re, html, math, random
from urllib.parse import urljoin
from xml.etree import ElementTree as ET

out=Path('docs')
out.mkdir(exist_ok=True)
base='https://cogno-us.github.io/alvorada-public/'
repo='https://github.com/cogno-us/cognous-institutional-governance'
src=repo+'/blob/main/research/'
data=json.loads(Path('content/research.json').read_text())
esc=lambda s:html.escape(s,quote=True)
def read(kind):
    for block in Path('content/'+kind+'.md').read_text().strip().split('\n---\n'):
        top,rest=block.split('\n',1)
        yield (*top.split(' | '),rest.strip().split('\n\n'))
essays=list(read('essays'))
cases=list(read('cases'))
nav={'ideas':'Ideas','cases':'Cases','tools':'Tools','research':'Research','library':'Library','about':'About'}
def link(h,t,cls=''):
    return f'<a class="{cls}" href="{esc(h)}">{t}</a>'
def local(k,t,cls=''):
    return link('@/'+k+'/',t,cls)
def art():
    random.seed(11)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 470"><defs><clipPath id="arch"><path d="M20 445V316a300 300 0 0 1 600 0v129Z"/></clipPath><pattern id="sky" patternUnits="userSpaceOnUse" width="6" height="4"><path d="M0 1h6" stroke="#b69b71" stroke-width=".55"/></pattern></defs><g clip-path="url(#arch)"><path fill="#f3e8d1" d="M0 0h640v450H0z"/><path fill="url(#sky)" d="M0 0h640v450H0z"/><circle cx="353" cy="191" r="99" fill="#dc5326"/>']
    for i in range(10):
        y=185+i*5
        svg.append(f'<path d="M242 {y}h222" stroke="#f7e9ce" stroke-width="{.6+i*.21}"/>')
    for i,(tone,ys) in enumerate([('#b9b6a0',[249,217,235,268,255,242,216,234,210]),('#889990',[215,253,264,282,298,271,254,221,193]),('#547777',[244,258,294,323,309,283,294,264,261]),('#30545c',[266,288,316,333,345,326,304,280,236]),('#163944',[299,334,342,374,361,352,332,311,324]),('#102a33',[355,363,386,401,390,370,377,363,335])]):
        pts=[]
        for x in range(0,641,5):
            j=min(x//80,7)
            y=ys[j]+(ys[j+1]-ys[j])*(x/80-j)+math.sin(x/15+i)*3+random.uniform(-2,2)
            pts.append(str(round(y)))
        path='M'+' '.join(f'{j*5},{y}' for j,y in enumerate(pts))
        svg.append(f'<g fill="{tone}"><path d="{path}V470H0Z"/><path id="ridge{i}" d="{path}" fill="none" stroke="#f6e5c4" stroke-width=".85"/>')
        for j in range(1,17):
            svg.append(f'<use href="#ridge{i}" transform="translate({-j if i%2 else j} {j*4})" opacity="{.68-j*.022:.2f}"/>')
        svg.append('</g>')
    svg.append('</g><path stroke="#172e34" fill="none" stroke-width="2.6" d="M144 165q12 -2 20 6q5 -11 18 -13M190 133q9 1 14 7q6 -8 15 -8M212 177q8 -1 13 5q4 -7 11 -8"/><path stroke="#172e34" d="M6 445H634M20 453h600"/></svg>')
    (out/'dawn.svg').write_text(''.join(svg))
art()
logo='<svg viewBox="0 0 50 36" width="44" aria-hidden="true"><g stroke="#cc4924" stroke-width="2">'+''.join(f'<path transform="rotate({a} 25 25)" d="M25 1v9"/>' for a in range(-80,81,16))+'</g><path fill="#cc4924" d="M14 25a11 11 0 0 1 22 0z"/><path stroke="currentColor" stroke-width="2" d="M1 26h48M8 31h34"/></svg>'
(out/'mark.svg').write_text(logo.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
brand=link('@/',logo+'Alvorada','brand')
search='<svg viewBox="0 0 24 24" width="21" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="M15 15l7 7"/></svg>'
pages=[]
def page(k,title,desc,body,category=None):
    folder=out/k
    folder.mkdir(exist_ok=True,parents=True)
    prefix='../' * (k.count('/')+1) if k else './'
    cat=category or nav.get(k.split('/')[0],'Home')
    links=''.join(local(x,y,'active' if y==cat else '') for x,y in nav.items())
    url=base+(k+'/' if k else '')
    markup=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Alvorada</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="@/mark.svg"><link rel="stylesheet" href="@/style.css"><link rel="alternate" type="application/rss+xml" href="@/feed.xml" title="Alvorada essays"><script src="@/app.js" defer></script></head>
<body><a href="#main" class="skip">Skip to content</a><header><div class="wrap bar">{brand}<nav id="nav">{links}</nav><a aria-label="Search Alvorada" class="find" href="@/search/">{search}</a><button aria-controls="nav" aria-expanded="false" id="menu">Menu</button></div></header>
<main class="wrap" id="main">{body}</main>
<footer><div class="wrap"><div>{brand}<p>Research on AI and institutional governance<br>André de Lima · Cognous</p></div><div>{local('about','About the research')}{link(repo,'Research repository ↗')}{link(repo+'/issues','Suggest a correction ↗')}{link('@/feed.xml','RSS feed')}</div></div></footer></body></html>"""
    (folder/'index.html').write_text(markup.replace('@/',prefix))
    if k!='search':
        pages.append([k,title,desc,cat,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',body))) if '/' in k else ''])
def heading(tag,title,desc):
    return f'<div class="intro"><small>{tag}</small><h1>{title}</h1><p>{desc}</p></div>'
def strip(t,url,label):
    return f'<div class="strip"><h2>{t}</h2>{local(url,label+" →")}</div>'
def row(k,t,subtitle,label):
    return local(k,f'<small>{label}</small><span><strong>{t}</strong><span>{subtitle}</span></span><b>↗</b>','row')
def paragraph(s):
    return '<h2>'+esc(s[3:])+'</h2>' if s.startswith('## ') else '<p>'+esc(s)+'</p>'
def cards(es):
    return '<div class="grid">'+''.join(local('ideas/'+k,f'<small>{tag}</small><h3>{title}</h3><p>{ps[0]}</p><em>Read essay →</em>','card') for k,title,tag,n,ps in es)+'</div>'
tools=local('tools/diagnostic','<small>01 &nbsp; / &nbsp; Guided exercise</small><h3>Can you correct an AI decision?</h3><p>Follow a disputed decision through six checks. Leave with a list of gaps to investigate.</p><em>Start the exercise →</em>','panel')+local('tools/gradient','<small>02 &nbsp; / &nbsp; Calculator</small><h3>Is protection keeping pace?</h3><p>Change the exposure and the harm averted. See how coverage and remaining loss can move in opposite directions.</p><em>Try the calculator →</em>','panel')
def case_row(c):
    n,tag,title,status,ps=c
    return row('cases/'+n,title,status,'Case '+n+' · '+tag)
page('','AI and institutional governance','Essays, case studies and practical tools for keeping AI decisions open to correction.',f"""
<section class="hero"><div><small><i></i> AI &amp; institutional governance</small><h1>As AI advances,<br>can we still <span>correct it?</span></h1>
<p>Alvorada studies who can challenge an AI decision, who can change it, and what happens to the people it affects.</p>
<div class="actions">{local('ideas/authority','Read the opening essay &nbsp; →','primary')}{local('cases','Explore cases','under')}</div></div>
<img width="640" height="470" src="@/dawn.svg" alt="An orange sun rising over layers of engraved hills"></section>
{strip('Essential ideas','ideas','All seven essays')}{cards(essays[1:4])}
{strip('From the casebook','cases','All cases')}{''.join(case_row(cases[i]) for i in [8,0,7])}
{strip('Try the tools','tools','All tools')}<div class="two">{tools}</div>""")
page('ideas','Ideas','Seven short essays on authority, dependence and the power to correct mistakes.',heading('The reading series','Ideas','Seven short essays on how institutions can keep control of the work they delegate.')+cards(essays))
for i,(k,title,tag,n,ps) in enumerate(essays):
    nxt=essays[(i+1)%len(essays)]
    page('ideas/'+k,title,ps[0],'<article>'+local('ideas','← All ideas')+heading('Essay 0'+str(i+1)+' &nbsp; / &nbsp; '+tag,title,ps[0])+'<small>Alvorada &nbsp; · &nbsp; 29 December 2026</small>'+''.join(map(paragraph,ps[1:]))+'<aside>Explore the evidence'+local('cases/'+n,'Case '+n+' · '+next(c[2] for c in cases if c[0]==n))+local('library/'+k,'Concept · '+data['concepts'][k][0][2:])+local('research','Tests and alternative explanations')+'</aside>'+local('ideas/'+nxt[0],'Next essay → '+nxt[1])+'</article>')
def filterbox(label):
    return f'<label class="filter">{label}<input type="search" id="filter" placeholder="Type to filter…" autocomplete="off"></label><div id="count" role="status"></div>'
page('cases','Cases','Twelve case studies with original records and practical exercises.',heading('Casebook','Cases','Twelve decisions drawn from the '+link(src+'ALVORADA_AUTHORITY_CASES.md','full case register ↗')+'. The numbers follow the original register.')+filterbox('Find a case')+'<div id="rows">'+''.join(case_row(c) for c in cases)+'</div>')
for n,tag,title,status,ps in cases:
    refs=''.join(link(u,esc(l.replace('*',''))+' ↗') for l,u in data['refs'][n])
    page('cases/'+n,title,ps[0],'<article>'+local('cases','← Casebook')+heading('Case '+n+' &nbsp; / &nbsp; '+tag,title,ps[0])+'<small>'+status+'</small><h2>What to look for</h2>'+paragraph(ps[1])+'<blockquote>'+ps[2]+'</blockquote><aside>Sources and limits'+refs+link(src+'ALVORADA_AUTHORITY_CASES.md#c'+n,'Full assessment ↗')+'</aside>'+local('tools/diagnostic','Try this with your own decision →')+'</article>')

page('tools','Tools','Practical exercises for assessing corrective capacity.',heading('Interactive','Tools','Use a real decision or try the examples. Your inputs stay in this page and disappear when it closes.')+'<div class="two">'+tools+'</div>')
qs=[
('Can someone detect a wrong outcome?','Sample decisions outside the flagged queue. Who checks the ones the system lets through?','Draw an independent sample of unflagged decisions.'),
('Can a reviewer challenge the evidence?','Could the reviewer obtain a record outside the system that supplied the original answer?','Find an independent record and identify who can obtain it.'),
('Can anyone stop the action in time?','Compare how long it takes to intervene with the last moment a commitment can be prevented.','Time an authorized stop in a simulation, including queued work.'),
('Can the affected person get a remedy?','A closed ticket may leave money unpaid. Look for proof of the actual outcome.','Reconcile a closed case against what the recipient received.'),
('Who can change the rule?','Can an affected person reach someone with standing to revise a faulty policy?','Trace a disputed rule to its owner and document the appeal route.'),
('Would correction survive a handoff?','Could replacement staff or a new supplier resolve an unfamiliar exception?','Repeat the exercise without the original reviewer or supplier.')]
checks=''.join(f'<fieldset data-action="{a}"><legend>{i}. {q}</legend><p>{h}</p>'+''.join(f'<label><input type="radio" required name="q{i}" value="{v}"> {v}</label>' for v in ['Demonstrated','Unknown','Gap'])+'</fieldset>' for i,(q,h,a) in enumerate(qs,1))
page('tools/diagnostic','Can you correct an AI decision?','A six-question exercise for testing practical control.','<article>'+local('tools','← Tools')+heading('Guided exercise','Can you correct an AI decision?','Pick one decision, the person affected and a deadline. Mark a capability demonstrated only if you can point to evidence. Unknown means you lack evidence. A gap is a known failure.')+f'<form id="diagnostic">{checks}<button class="primary">Review next steps →</button> <button type="reset">Reset</button></form><div id="result" tabindex="-1"></div><p>This is a discussion aid. It provides no certification or validated score.</p></article>')
fields=''.join(f'<fieldset><legend>{name} period</legend>'+''.join(f'<label>{label}<input type="number" value="{value}" name="{k}{i}" step="any" min="0" required></label>' for label,k,value in [('Exposure without controls','d',dv),('Net loss averted','c',cv)])+'</fieldset>' for i,(name,dv,cv) in enumerate([('First',100,80),('Second',200,170)]))
page('tools/gradient','Governability Gradient calculator','Compare coverage, residual loss and the direction of change.','<article>'+local('tools','← Tools')+heading('Calculator','Is protection keeping pace?','Compare two equal periods for the same group in the same loss units. The starting numbers are invented. Try replacing them with your own estimates.')+f'<form id="gradient"><div class="two">{fields}</div><button type="reset">Reset example</button></form><div id="result" aria-live="polite"></div><h2>Reading the result</h2><p>Coverage is net loss averted divided by exposure. Residual loss is exposure minus net loss averted. The gradient is the natural logarithm of second coverage divided by first coverage. Zero coverage leaves the logarithm undefined.</p><p>For this simple model, enter positive exposure and between zero and that amount averted. Subtract harms caused by controls when estimating net prevention. If those harms exceed the benefits, report the loss directly. Keep staff hours and loss units separate.</p>'+local('ideas/gradient','Read the worked example →')+'</article>')
page('library','Library','Concepts and a bibliography of AI governance research.',heading('Reference','Library','Choose a concept for a short definition and a practical question. Follow the source link for the full treatment.')+local('library/bibliography','Browse the bibliography →','primary')+filterbox('Find a concept')+'<div id="rows">'+''.join(row('library/'+k,t[2:],'','Concept') for k,(t,p) in sorted(data['concepts'].items(),key=lambda i:i[1][0]))+'</div>'+link(src+'concepts/README.md','All 248 research concepts ↗','under'))
prompts=[
'Who controls the evidence, the rule and the final action? Can each be challenged independently?',
'Can someone refuse a recommendation without losing the service?',
'Find a warning that reached a reviewer but never changed the outcome. What happened next?',
'Which absolute loss is hidden by the change in coverage?',
'What useful work would an additional reviewer have to give up?',
'Would another control make it harder to challenge the people responsible for oversight?',
'What would have to change for a simpler control to become preferable?',
'Which limit can two locally authorized actions breach together?',
'Can the named owner exercise the power to halt a process during peak demand?',
'Can a supplier stop a service that a customer cannot restore?',
'Who must do what for the affected person, and by when?',
'After a successful rollback, whose losses still need to be repaired?',
'Could the reviewer see a mistake in the shared reference data?',
'What can still be done if the provider stops cooperating?',
'Which cost will the next team inherit from this month’s productivity gain?',
'How many unresolved assumptions remain after the work is accepted?',
'Who decides which exceptions the recipient will hear about?',
'How many steps does it take to reject a recommendation compared with accepting it?',
'Which uncertainty disappears between the original report and the executive summary?',
'How long would independent review remain possible after the last expert leaves?',
'What independent record confirms the action that actually occurred?',
'What does a reviewer lose by honoring a valid warning?',
'Who can tell which suggestion is worth acting on before assistance begins?',
'Which urgent cases receive less attention when routine reviews expand?',
'What would it take to reclaim a decision previously delegated to a vendor?']
for k,q in zip('authority agency loops gradient paradox orders optimal composition control relational rights reversibility independence dependence debt verification-debt disclosure-authority corrective-friction-asymmetry corrective-information-bottleneck control-retention-horizon independent-action-reconciliation intervention-incentive-compatibility initial-competence-threshold corrective-attention-allocation authority-recoverability'.split(),prompts,strict=True):
    t,p=data['concepts'][k]
    page('library/'+k,t[2:],p,'<article>'+local('library','← Library')+heading('Concept',t[2:],esc(p))+'<h2>Ask in practice</h2><blockquote>'+q+'</blockquote>'+link(src+'concepts/'+k+'.md','Read the full research entry ↗')+'</article>')
rows=''
for name,url,status,note,ref in data['sources']:
    rows+=f'<section data-status="{status}"><small>{status}</small><h3>'+link(url,esc(name)+' ↗')+'</h3><p>'+esc(note)+'</p>'+(link(src+ref,'Read assessment ↗') if ref else '')+'</section>'
page('library/bibliography','Bibliography','Find studies by subject and review status.',heading('Library','Bibliography','Analyzed works have a substantive assessment. Targeted reviews cover selected material. Pending entries pose questions for future work. See also the '+link(src+'bibliography/cases.md','source register for all 42 cases ↗')+'.')+'<label>Review status <select id="status"><option>All</option><option>Analyzed</option><option>Targeted</option><option>Pending</option></select></label>'+filterbox('Find a source')+'<div id="rows">'+rows+'</div>')
tests=''
for name,_,claim,rival,target in data['tests']:
    tests+=f'<details><summary>{name}</summary><p>{claim}</p><p><b>Alternative explanation</b> · {rival}</p>'+link(src+'propositions/'+target.split('(')[1][:-1],'Read the proposed test ↗')+'</details>'
page('research','Research','Twelve hypotheses and the evidence that would challenge them.',heading('Research program','What would change our minds?','Each of these twelve hypotheses has a competing explanation. Open one to compare the two and follow the proposed test. These are research designs, with no trial results claimed.')+tests+'<aside>Research materials'+link(src+'propositions/README.md','Eight foundational propositions ↗')+link(src+'ALVORADA_RESEARCH_SYNTHESIS.md','Research synthesis and evidence limits ↗')+link(src+'ALVORADA_GOVERNABILITY_INDEX.md','Proposed Governability Index ↗')+local('library/bibliography','Bibliography →')+'</aside>')
page('about','About Alvorada','Research by André de Lima on AI and institutional governance.','<article>'+heading('About','Alvorada','Alvorada means daybreak in Portuguese. This research project asks how people can retain the power to question and correct institutions as those institutions delegate more work to AI.')+f"""<h2>Who is behind it?</h2><p>André de Lima leads this work and founded Cognous, a company developing AI governance technology. He has a commercial interest in this subject. The exercises here need no Cognous product. AI tools assist with research, drafting and website production.</p>
<h2>How to read the evidence</h2><p>The cases are selected to illuminate mechanisms. They cannot tell us how often governance fails. Case pages distinguish reported events, allegations and experimental findings from questions to try in practice. The tools illustrate proposed methods. Their usefulness needs independent testing.</p>
<h2>Optimal Governance</h2><p>The book in progress asks how institutions can increase capability without losing the power to correct it. The essays introduce its main arguments, including ways the evidence might challenge them.</p>
<h2>Corrections and collaboration</h2><p>For a correction, include the page, disputed claim and a public source. Please omit personal records and confidential material. Issues are public.</p>{link(repo+'/issues','Open the research discussion on GitHub ↗')}</article>""")
page('search','Search','Search essays, concepts, studies and cases.',heading('Alvorada','Search','Search by title, topic or author across the public edition.')+'<label>Search the site<input type="search" autofocus id="query" placeholder="Try authority, education or oversight"></label><div id="count" role="status"></div><div id="matches"></div>')
for name,url,status,note,ref in data['sources']:
    pages.append(['library/bibliography',name,note,'Source · '+status,url])
(out/'index.json').write_text(json.dumps(pages,ensure_ascii=False))
sm=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for k in sorted({v[0] for v in pages}):
    ET.SubElement(ET.SubElement(sm,'url'),'loc').text=base+(k+'/' if k else '')
ET.ElementTree(sm).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
rss=ET.Element('rss',version='2.0')
channel=ET.SubElement(rss,'channel')
for key,v in [('title','Alvorada'),('link',base),('description','Essays on AI and institutional governance')]:
    ET.SubElement(channel,key).text=v
for k,title,tag,n,ps in essays:
    item=ET.SubElement(channel,'item')
    for key,v in [('title',title),('link',base+'ideas/'+k+'/'),('guid',base+'ideas/'+k+'/'),('description',ps[0])]:
        ET.SubElement(item,key).text=v
ET.ElementTree(rss).write(out/'feed.xml',encoding='utf-8',xml_declaration=True)
(out/'.nojekyll').touch()

