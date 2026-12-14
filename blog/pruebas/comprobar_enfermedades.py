from html.parser import HTMLParser
from urllib.parse import urlparse,urljoin,unquote
from pathlib import Path
import re,json,xml.etree.ElementTree as X
root=Path(__file__).resolve().parents[2]
ids=[a['id'] for a in json.loads((root/'_fuentes/enfermedades/articulos.json').read_text())['articulos']]
html=[root/'enfermedades.html',*root.glob('enfermedades/categoria/*.html'),*[root/f'enfermedades/{i}.html' for i in ids]]
class Parser(HTMLParser):
 def __init__(self,s):
  super().__init__();self.urls=[];self.ids=set();self.feed(s)
 def handle_starttag(self,t,att):
  a=dict(att);self.ids.update([a['id']] if 'id' in a else [])
  if t in ('a','img','script','link'):self.urls.extend(a[k] for k in ('href','src') if a.get(k))
miss=set(); broken=set(); ct=0
for p in html:
 t=p.read_text(); z=Parser(t)
 for u in z.urls:
  x=urlparse(urljoin('https://granjarentable.com/'+p.relative_to(root).as_posix(),u))
  if x.netloc!='granjarentable.com':continue
  if x.path.startswith(('/tienda/','/ebooks/','/razas/','/blog/','/enfermedades/','/img/','/js/','/css/')) or x.path.endswith('.html'):
   f=root/unquote(x.path.lstrip('/'))
   if f.is_dir(): f=f/'index.html'
   if not f.exists():miss.add((str(p.relative_to(root)),x.path))
   elif x.fragment and x.path.startswith('/enfermedades/') and f.suffix=='.html' and x.fragment not in Parser(f.read_text()).ids:broken.add((x.path,x.fragment))
   ct+=1
if miss or broken: print('missing',miss,'broken',broken)
assert not miss and not broken
paths=[root/f'enfermedades/{i}.html' for i in ids];locs=[n.text for n in X.parse(root/'sitemap.xml').getroot().findall('.//{*}loc')]
for p in paths:
 t=p.read_text()
 assert 'Fuentes de consulta' in t and 'llama al veterinario' in t and 'enf-ph' not in t and 'en preparación' not in t and 'notaEditorial' not in t
 assert not re.search('antibiótico|medicamento|dosis',re.search('<article class="enf-lectura">.*?</article>',t,re.S)[0],re.I)
 assert locs.count('https://granjarentable.com/'+p.relative_to(root).as_posix())==1
 assert ("datePublished" in t) == (p.stem in {"coriza","coccidiosis","acaro-rojo"}) and '"dateModified": "2026-12-14"' in t
print(len(ids),'fichas,',len(html),'páginas,',ct,'referencias internas comprobadas, 17 sitemap únicos')
