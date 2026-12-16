from datetime import date
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlparse,urljoin,unquote
from pathlib import Path
import re,json,xml.etree.ElementTree as X
root=Path(__file__).resolve().parents[2]
datos=json.loads((root/'_fuentes/enfermedades/articulos.json').read_text())
portada=root/'enfermedades.html'
fichas={root/f"enfermedades/{a['id']}.html":a for a in datos['articulos']}
completas=fichas
activas={a['categoria'] for a in completas.values()}
categorias={root/f"enfermedades/categoria/{c['id']}.html":c['id'] for c in datos['categorias']}
html=[portada,*categorias,*fichas]
assert datos['indexacionClinica'] is False
assert datos['indexacionVerificada'] is False
assert len(fichas)==29 and len(categorias)==len(activas)==10 and len(html)==40
indexables=set()
locs=[n.text.strip() for n in X.parse(root/'sitemap.xml').getroot().findall('.//{*}loc')]
class Parser(HTMLParser):
 def __init__(self,s):
  super().__init__();self.urls=[];self.ids=set();self.canonical=[];self.robots=[];self.enlaces=set();self.feed(s)
 def handle_starttag(self,t,att):
  a=dict(att);self.ids.update([a['id']] if 'id' in a else [])
  if t=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if t=='meta' and a.get('name')=='robots':self.robots.append(a.get('content'))
  if t=='a' and a.get('href'):self.enlaces.add(a['href'])
  if t in ('a','img','script','link'):self.urls.extend(a[k] for k in ('href','src') if a.get(k))
miss=set(); broken=set(); ct=0
bienestar=json.loads((root/'_fuentes/enfermedades/bienestar.json').read_text())
anexos=[root/f"enfermedades/bienestar-{a['slug']}.html" for a in bienestar]
assert len(set(html+anexos))==48
for p in html+anexos:
 t=p.read_text(); z=Parser(t)
 assert t.count('<h1>')==1 and 'undefined' not in t and 'application/ld+json' not in t,p
 assert 'adsbygoogle' not in t,p
 url='https://granjarentable.com/'+p.relative_to(root).as_posix()
 assert z.canonical==[url],p
 assert z.robots==['index,follow' if p in indexables else 'noindex,follow'],p
 assert locs.count(url)==int(p in indexables),p
 if p==portada:
  for ruta in categorias:
   assert (ruta.relative_to(root).as_posix() in z.enlaces)==(categorias[ruta] in activas),ruta
  for ruta in fichas:
   assert (ruta.relative_to(root).as_posix() in z.enlaces)==(ruta in completas),ruta
 if p in categorias:
  for ruta,a in completas.items():
   if a['categoria']==categorias[p]:assert '../'+ruta.name in z.enlaces,ruta
 for u in z.urls:
  x=urlparse(urljoin(url,u))
  if x.netloc!='granjarentable.com':continue
  if x.path.startswith(('/tienda/','/ebooks/','/razas/','/blog/','/enfermedades/','/img/','/js/','/css/')) or x.path.endswith('.html'):
   f=root/unquote(x.path.lstrip('/'))
   if f.is_dir(): f=f/'index.html'
   if not f.exists():miss.add((str(p.relative_to(root)),x.path))
   elif x.fragment and (x.path=='/enfermedades.html' or x.path.startswith('/enfermedades/')) and f.suffix=='.html' and x.fragment not in Parser(f.read_text()).ids:broken.add((x.path,x.fragment))
   ct+=1
if miss or broken: print('missing',sorted({url for path,url in miss}),'broken',broken)
assert not miss and not broken
for p,ficha in completas.items():
 t=p.read_text()
 assert 'Fuentes de consulta' in t and 'veterinario' in t and 'enf-ph' not in t and 'en preparación' not in t and 'notaEditorial' not in t
 lectura=re.search('<article class="enf-lectura">.*?</article>',t,re.S)[0]
 assert not re.search('antibiótico|medicamento|dosis',lectura,re.I),p
 assert len(ficha['registro'])>=3,p
 if ficha.get('registro'):
  assert '<h2>Qué datos comunicar</h2>' in t and all(x in unescape(t) for x in ficha['registro']),p
  assert all(fuente['url'] in Parser(t).enlaces for fuente in ficha['fuentes']),p
 assert '<table class="enf-resumen">' in t and 'Primeros pasos seguros' in t and 'Huevos, carne y cadáveres' in t,p
 assert ficha['notaEditorial'] in unescape(t) and ficha['personas'] in unescape(t),p
 assert 'Publicidad' not in t and 'ad-slot' not in t and 'adsbygoogle' not in t,p
 for fuente in ficha['fuentes']:
  assert fuente['url'] in Parser(t).enlaces and fuente['consultada'] in t and fuente['respalda'] in unescape(t),p
 assert ficha['nivelOficial']['texto'] in unescape(t) and ficha['urgencia'] in unescape(t),p
 revision=date.fromisoformat(ficha['actualizado']).isoformat()
 assert 'Ficha en revisión editorial' in t and 'application/ld+json' not in t,p
 assert f'<time datetime="{revision}">{revision}</time>' in t,p
print(len(completas),'fichas en borrador,',len(activas),'categorías activas,',len(html+anexos),'páginas,',ct,'referencias internas comprobadas,',len(indexables),'URLs únicas en sitemap')

# El aviso urgente se representa como HTML y nunca depende del filtro.
def aviso_unico(t):
 a=re.findall(r'<aside class="enf-oficial" aria-label="Aviso urgente">.*?</aside>',t,re.S)
 assert len(a)==1 and "Dónde avisar:" in a[0]
 assert ' hidden' not in a[0]
 return a[0]
t=(root/'enfermedades.html').read_text()
a=aviso_unico(t)
assert t.index(a)<t.index('id="enf-buscar"')
assert 'Buscar fichas por signos' in t and '¿Qué le pasa a mi gallina?' not in t
assert 'Para leer:' in a and 'enfermedades/gripe-aviar.html' in a and 'enfermedades/newcastle.html' in a
for i in ('gripe-aviar','newcastle'):
 t=(root/f'enfermedades/{i}.html').read_text()
 a=aviso_unico(t)
 assert t.index(a)<t.index('Fuentes de consulta')
 assert 'No esperes a confirmarlo en casa' in a
print('Aviso urgente visible, buscador orientativo y rutas separadas de fuentes')

# El aviso de cualquier especie y la orientación por producción siguen disponibles sin JS.
for i in ('engorde','ponedoras','codornices','aviso-urgente'):
 assert i in Parser(portada.read_text()).ids,i
indice=portada.read_text()
for destino in ('engorde','ponedoras','codornices','aviso-urgente','enf-que','especies','bienestar-por-fase','contenido'):
 assert f'id="{destino}" tabindex="-1"' in indice,destino
for i in ('engorde','ponedoras','codornices'):
 assert '#'+i in Parser(indice).enlaces,i
assert 'Coturnix japonica' in indice and 'Colinus virginianus' in indice
assert 'blog/codornices-senales-enfermedad.html' in Parser(indice).enlaces
assert '/enteritis-ulcerativa/' in indice and '/welfare-quail-farm' in indice
for p in [portada,*fichas]:
 t=p.read_text()
 assert t.count('aria-label="Aviso urgente"')==1,p
 if p!=portada and p.name not in ('gripe-aviar.html','newcastle.html','viricas.html'):
  assert any(u.endswith('enfermedades.html#aviso-urgente') for u in Parser(t).enlaces),p
for p,ficha in completas.items():
 etiqueta=datos['poblaciones'][ficha['poblacion']]
 for archivo in [portada,root/'enfermedades/categoria'/(ficha['categoria']+'.html'),p]:
  t=archivo.read_text()
  if archivo==p:
   assert ficha["alcance"] in unescape(t),p
   continue
  else:
   t=re.search(r'<article [^>]*data-enf="'+re.escape(ficha['id'])+'".*?</article>',t,re.S)[0]
  assert '<p class="enf-alcance"><strong>'+etiqueta+'</strong></p>' in unescape(t),archivo
print('Ámbito de cada ficha y tarjeta, avisos de urgencia y rutas por especie correctos')

buscador=indice.split('id="enf-resultados"',1)[1].split('id="enf-nota"',1)[0]
grupo=indice.split('id="enf-codorniz"',1)[1].split('</section>',1)[0]
for p,ficha in fichas.items():
 marca='data-enf="'+ficha['id']+'"'
 assert indice.count(marca)==1,p
 assert (marca in grupo)==(ficha['categoria']=='codorniz'),p
 assert (marca in buscador)==(ficha['categoria']!='codorniz'),p
# El directorio y los canales de influenza aviar no son intercambiables.
for p in (portada,root/'enfermedades/categoria/viricas.html',root/'enfermedades/gripe-aviar.html',root/'enfermedades/newcastle.html'):
 aviso=aviso_unico(p.read_text())
 rutas=Parser(aviso).enlaces
 for host in ('www.mapa.gob.es','www.ica.gov.co','www.argentina.gob.ar','www.sag.gob.cl','www.senasa.gob.pe'):
  assert any(urlparse(url).hostname==host for url in rutas), (p,host)
 assert 'https://www.senasa.gob.pe/senasacontigo/peru-fortalece-protocolos-de-respuesta-ante-llegada-de-aves-migratorias/' in rutas
 assert aviso.index('influenza aviar') < aviso.index('class="enf-canales"')
 assert not re.search(r'(?:mailto:|tel:)', aviso, re.I)
assert indice.index('id="enf-consejo"') < indice.index('id="enf-resultados"') < indice.index('id="enf-nota"')
assert len(re.findall('data-sintoma="',indice))==len(datos['sintomas'])==14
for signo in datos['sintomas']:
 assert signo['nota'] in unescape(indice) and len(set(signo['articulos'])) >= 2
 if signo['alarma']:assert signo['textoAlarma'] in unescape(indice)
for p in html:
 t=p.read_text()
 assert t.count('<h1>')==1 and len(unescape(re.search(r'<title>(.*?)</title>',t)[1]))<=60,p
 assert len(unescape(re.search(r'<meta name="description" content="([^"]*)"',t)[1]))<=150,p
 assert 'Publicidad' not in t and 'adsbygoogle' not in t,p
 assert 'codornices-senales-enfermedad.webp' not in t,p
coriza=(root/'blog/coriza-infecciosa-moquillo-ojos.html').read_text()
assert Parser(coriza).robots==['noindex,follow']
assert '<main id="contenido" tabindex="-1"' in coriza
assert '<noscript><style>header.top{position:static}' in coriza
for marca in ('data-anuncio-tercio', 'data-anuncios-arriba', 'data-banner-ebook', 'banner-amazon', 'adsbygoogle', 'data-ad-slot', 'rel="sponsored', 'amazon.com/', 'amzn.to/'):
 assert marca not in coriza,marca
assert 'https://granjarentable.com/blog/coriza-infecciosa-moquillo-ojos.html' not in locs
assert 'Pendiente de revisión veterinaria' in unescape(coriza)
assert 'codornices-senales-enfermedad' not in coriza and 'Confidence24' in coriza and 'CC BY-SA 4.0' in coriza
print("Alertas, atribución de la imagen, títulos, descripciones y exclusiones correctos")

# Los textos clínicos nuevos o reescritos no recomiendan fichas sin firma;
# las referencias de artículos anteriores se conservan según main.
for ref in Parser(coriza).enlaces:
 u=urlparse(urljoin("https://granjarentable.com/blog/coriza-infecciosa-moquillo-ojos.html",ref))
 assert not (u.netloc=="granjarentable.com" and u.path.startswith("/enfermedades/")),(ref,)

# El parte es estático y no retrasa la vía de aviso ni recoge datos.
assert indice.index('id="aviso-urgente"') < indice.index('href="#parte-lote"') < indice.index('id="parte-lote"')
parte=indice.split('id="parte-lote"',1)[1].split('</section>',1)[0]
assert 'Ejemplo ficticio' in parte and 'sin medir' in parte
assert not re.search(r'<(?:form|input|textarea|script)\b', parte, re.I)
for ancla in ('aviso-urgente','engorde','ponedoras','codornices','enf-que'):
 assert f'#{ancla}' in Parser(parte).enlaces and indice.count(f'id="{ancla}"')==1, ancla
print("Parte de observación por recinto, retorno y vías de aviso correctos")

# El parte imprimible es accesible sin JS y sin recopilar información.
assert indice.count('id="hoja-recinto"')==1 and '#hoja-recinto' in Parser(parte).enlaces
assert indice.index('id="aviso-urgente"') < indice.index('href="#hoja-recinto"')
hoja=indice.split('id="hoja-recinto"',1)[1].split('</section>',1)[0]
assert '<dl class="enf-hoja">' in hoja and hoja.count('<dt>')==hoja.count('<dd>')==7
assert not re.search(r'<(?:form|input|textarea|script|button)\b|\bhidden\b|contenteditable',hoja,re.I)
for nombre in ('Pollos de engorde','Gallinas ponedoras','Codorniz japonesa','sin medir','Seguimiento acordado'):
 assert nombre in hoja, nombre
assert '#aviso-urgente' in Parser(hoja).enlaces
for archivo in [*fichas,*anexos]:
 assert '../enfermedades.html#hoja-recinto' in Parser(archivo.read_text()).enlaces,archivo
assert any('#enf-categorias' in Parser(x).enlaces for x in re.findall(r'<noscript>(.*?)</noscript>',indice,re.S))
print('Parte estático, acceso por categoría sin JS y 37 enlaces a la hoja de registro comprobados')

bienestar=json.loads((root/'_fuentes/enfermedades/bienestar.json').read_text())
assert len(bienestar)==8 and len({f['slug'] for f in bienestar})==8
assert {'Pollo de engorde','Gallina ponedora','Codorniz japonesa'}=={f['grupo'].split(' · ')[0] for f in bienestar}
for f in bienestar:
 rel=f"enfermedades/bienestar-{f['slug']}.html"
 url='https://granjarentable.com/'+rel
 pagina=(root/rel).read_text()
 parser=Parser(pagina)
 assert rel in Parser(indice).enlaces and parser.canonical==[url]
 assert parser.robots==['noindex,follow'] and url not in locs
 assert pagina.count('aria-label="Aviso urgente"')==1
 if f.get('ficha'):
  assert f['ficha']+'.html' in parser.enlaces
  assert '/'+rel in Parser((root/'enfermedades'/(f['ficha']+'.html')).read_text()).enlaces
 if f.get('urlComplementaria'): assert f['urlComplementaria'] in parser.enlaces
 assert f['url'] in parser.enlaces and 'Pendiente de revisión veterinaria' in pagina
 for destino in ('aviso-urgente','parte-lote','bienestar-por-fase'):
  assert f'../enfermedades.html#{destino}' in parser.enlaces and destino in Parser(indice).ids
print('8 fichas de bienestar por fase, enlazadas, noindex y fuera del sitemap')
