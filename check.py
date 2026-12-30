"""Check the generated site without network access."""
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
import json
root=Path('docs').resolve()
class Check(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k not in ('href','src') or v.startswith(('https://','#')):
                continue
            target=(file.parent/v).resolve()
            if target.is_dir(): target=target/'index.html'
            assert target.is_relative_to(root) and target.is_file(), (file,v)
for file in root.rglob('*.html'):
    html=file.read_text()
    assert html.count('<h1>')==1 and '@/' not in html
    Check().feed(html)
for file in [*root.glob('*.svg'),*root.glob('*.xml')]: ET.parse(file)
pages=json.loads((root/'index.json').read_text())
for k,t,d,c,s in pages:
    assert (root/k/'index.html').is_file()
    if c.startswith('Source ·'): assert s.startswith('https://')
assert len([p for p in pages if p[0].startswith('ideas/')])==7
assert len([p for p in pages if p[0].startswith('cases/')])==12
assert len([p for p in pages if p[0].startswith('library/') and p[0]!='library/bibliography'])==25
print('Internal links, search targets, XML, SVG and collection counts passed.')
