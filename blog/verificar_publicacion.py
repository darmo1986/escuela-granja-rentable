#!/usr/bin/env python3
"""Comprueba el sitio construido antes de subir el artefacto a Pages."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

try:
    from generar import MetadatosSitemap, SITIO
    from sin_tienda import documento, retirada
except ModuleNotFoundError:
    from blog.generar import MetadatosSitemap, SITIO
    from blog.sin_tienda import documento, retirada


class Destacados(HTMLParser):
    def __init__(self):
        super().__init__()
        self.primero = None
        self.promo_antes = False
        self.rotativo = False
        self.controles = set()

    def handle_starttag(self, tag, attrs):
        datos = dict(attrs)
        if self.primero is None and 'data-promo-carousel' in datos:
            self.promo_antes = True
        self.controles.update(datos.keys() & {'data-hero-prev', 'data-hero-next', 'data-hero-pause'})
        if 'data-hero' in datos:
            self.rotativo = True
        if self.primero is None and tag == 'a' and 'data-inicio-curso' in datos:
            self.primero = datos


def errores_robots(robots):
    """Comprobar el anuncio del mapa de este sitio en el artefacto de Pages."""
    if not robots.is_file():
        yield 'Falta robots.txt en el sitio construido.'
        return
    mapa = SITIO + '/sitemap.xml'
    for linea in robots.read_text(encoding='utf-8-sig').splitlines():
        campo, _, valor = linea.partition('#')[0].partition(':')
        if campo.strip().lower() == 'sitemap' and valor.strip() == mapa:
            return
    yield f'robots.txt no anuncia {mapa}'


def errores_sitemap(sitemap, paginas):
    if not sitemap.is_file():
        yield 'Falta el sitemap en el sitio construido.'
        return
    try:
        raiz = ElementTree.parse(sitemap).getroot()
    except ElementTree.ParseError as error:
        yield f'XML del sitemap no válido: {error}'
        return
    # Solo los hijos directos del mismo espacio de nombres, sin incluir image:loc.
    if raiz.tag.rsplit('}', 1)[-1] != 'urlset':
        yield 'Falta el elemento urlset en el sitemap.'
        return
    ns = raiz.tag.removesuffix('urlset')
    entradas = raiz.findall(ns + 'url')
    if not entradas:
        yield 'El sitemap no contiene entradas url.'
        return
    urls = []
    for numero, entrada in enumerate(entradas, 1):
        destinos = entrada.findall(ns + 'loc')
        url = (destinos[0].text or '').strip() if len(destinos) == 1 else ''
        if not url:
            yield f'La entrada {numero} del sitemap debe tener un único elemento loc con texto.'
            continue
        if not url.startswith(SITIO + '/'):
            yield f'URL fuera del sitio en el sitemap: {url}'
            continue
        urls.append(url)
    if len(urls) != len(set(urls)):
        yield 'El sitemap contiene URL duplicadas.'
    for url in urls:
        if retirada(urlsplit(url).path):
            yield 'Destino retirado en sitemap: ' + url
    yield from errores_html_sitemap(urls, paginas)


def errores_html_sitemap(urls, paginas):
    """Comprobar solo el HTML local que el sitemap ya incluye."""
    for url in urls:
        ruta = unquote(urlsplit(url).path[1:])
        if not ruta or ruta.endswith('/'):
            ruta += 'index.html'
        if not ruta.endswith('.html'):
            continue
        if ruta not in paginas:
            yield f'Falta el HTML del sitemap: {url}'
            continue
        meta = MetadatosSitemap()
        meta.feed(paginas[ruta].read_text(encoding='utf-8'))
        meta.close()
        if meta.noindex:
            yield f'Página noindex en sitemap: {url}'
        if any(urljoin(url, href) != url for href in meta.canonicals):
            yield f'Canónica distinta en sitemap: {url}'


def verificar_salida(destino, version, posts, categorias):
    destino = Path(destino)
    errores = []
    index = destino / 'index.html'
    if not index.is_file():
        return ['Falta index.html en el sitio construido.']
    html = index.read_text(encoding='utf-8')
    lector = Destacados()
    lector.feed(html)
    primero = lector.primero or {}
    if primero.get('href') != 'curso.html' or lector.promo_antes or (lector.rotativo and len(lector.controles) != 3):
        errores.append('El curso debe ser la acción principal antes de las promociones y el carrusel debe permitir navegar y pausar.')
    visibles = [p for p in posts if p.get('publicar') and not p.get('noindex')]
    recientes = re.search(r'<section[^>]*aria-labelledby="recientes-titulo"[^>]*>(.*?)</section>', html, re.S)
    tarjetas = re.findall(r'class="gr-article"', recientes.group(1)) if recientes else []
    if len(tarjetas) != min(3, len(visibles)):
        errores.append('La portada no contiene las novedades regeneradas.')
    paginas = [index]
    for post in posts:
        if not post.get('publicar'):
            continue
        pagina = destino / 'blog' / (post['slug'] + '.html')
        if not pagina.is_file():
            errores.append('Falta el artículo publicado: ' + post['slug'])
        else:
            paginas.append(pagina)
    for slug in categorias:
        if not (destino / 'blog' / (slug + '.html')).is_file():
            errores.append('Falta la categoría: ' + slug)
    for pagina in paginas:
        texto = pagina.read_text(encoding='utf-8')
        for asset in ['config', 'app', 'site']:
            if not re.search(r'js/' + asset + r'\.js\?v=' + re.escape(version) + r'["\']', texto):
                errores.append(str(pagina.relative_to(destino)) + ': versión común ausente en ' + asset + '.js')
    for ruta in ('tienda.html', 'comparativas.html', 'ebooks/index.html', 'guias.html', '404.html'):
        if not (destino / ruta).is_file():
            errores.append('Falta una ruta que debe conservarse: ' + ruta)
    for ruta in ('tienda', 'comparativas', 'recomendados.html'):
        if (destino / ruta).exists():
            errores.append('Escaparate aún incluido: ' + ruta)
    html_publicados = {}
    for pagina in destino.rglob('*.html'):
        rel = pagina.relative_to(destino).as_posix()
        html_publicados[rel] = pagina
        for tipo, url in documento(rel, pagina.read_text(encoding='utf-8')).enlaces:
            errores.append(f'{rel}: destino retirado ({tipo}): {url}')
    errores.extend(errores_robots(destino / 'robots.txt'))
    errores.extend(errores_sitemap(destino / 'sitemap.xml', html_publicados))
    for ruta in ('manifest.webmanifest', 'sw.js', 'js/pwa.js',
                 'img/icon-192.png', 'img/icon-512.png',
                 'img/icon-maskable-512.png', 'img/apple-touch-icon.png',
                 'app-gallinas/manifest.webmanifest',
                 'app-codornices/huevos/manifest.webmanifest',
                 'app-codornices/carne/manifest.webmanifest'):
        if not (destino / ruta).is_file():
            errores.append('Falta un archivo de la app instalable: ' + ruta)
    for ruta in ('index.html', 'app.html', 'app-gallinas/index.html',
                 'app-codornices/huevos/index.html', 'app-codornices/carne/index.html',
                 'calculadora.html', 'hoja-registro-puesta.html'):
        pagina = destino / ruta
        if pagina.is_file() and 'rel="manifest"' not in pagina.read_text(encoding='utf-8'):
            errores.append('Página sin enlace al manifiesto de instalación: ' + ruta)
    for privado in ['_articulos', '_fuentes', 'blog/plantillas', 'blog/pruebas', 'blog/generar.py', 'blog/sin_tienda.py', 'blog/verificar_publicacion.py', 'blog/iconos_pwa.py', 'blog/aplicar_pwa.py']:
        if (destino / privado).exists():
            errores.append('El sitio construido contiene una fuente interna: ' + privado)
    errores.extend(errores_enlaces(destino))
    return errores


class Enlaces(HTMLParser):
    def __init__(self):
        super().__init__()
        self.base = None
        self.hrefs = set()
        self.salto = None

    def handle_starttag(self, tag, attrs):
        if tag not in ('base', 'a', 'area', 'meta'):
            return
        datos = dict(attrs)
        if tag == 'base' and self.base is None:
            self.base = datos.get('href')
        elif tag in ('a', 'area') and datos.get('href'):
            self.hrefs.add(datos['href'])
        elif tag == 'meta' and (datos.get('http-equiv') or '').lower() == 'refresh':
            salto = re.fullmatch(r'\s*0\s*;\s*url\s*=\s*(.+)', datos.get('content') or '', re.I)
            if salto:
                self.salto = salto[1].strip().strip('"\'')
                self.hrefs.add(self.salto)


def errores_enlaces(destino):
    """Comprobar el artefacto local sin abrir enlaces ni depender del sitemap."""
    try:
        from sin_tienda import HOSTS, SITIO
    except ModuleNotFoundError:
        from blog.sin_tienda import HOSTS, SITIO

    archivos = {p.relative_to(destino).as_posix() for p in destino.rglob('*') if p.is_file()}
    saltos = {}
    for rel in sorted(r for r in archivos if r.endswith('.html')):
        lector = Enlaces()
        lector.feed((destino / rel).read_text(encoding='utf-8'))
        lector.close()
        base = urljoin(f'{SITIO}/{rel}', lector.base or '')
        for href in sorted(lector.hrefs):
            url = urlsplit(urljoin(base, href))
            if url.scheme not in ('http', 'https') or url.hostname not in HOSTS:
                continue
            ruta = unquote(url.path).lstrip('/')
            if not ruta or ruta.endswith('/'):
                ruta += 'index.html'
            elif ruta + '/index.html' in archivos:
                ruta += '/index.html'
            if ruta not in archivos:
                yield f'{rel}: destino interno ausente: {href}'
            elif href == lector.salto:
                saltos[rel] = ruta
    # Basta examinar el salto siguiente para detectar cadenas sin recorrer un ciclo.
    for origen, ruta in saltos.items():
        if origen == ruta:
            yield f'{origen}: redirección a sí misma'
        elif ruta in saltos:
            yield f'{origen}: redirección encadenada a {ruta}'


def main():
    from generar import VERSION_ACTIVOS, CATEGORIAS, cargar_posts
    raiz = Path(__file__).resolve().parents[1]
    posts, errores = cargar_posts(raiz, False)
    if not errores:
        errores = verificar_salida(raiz / (sys.argv[1] if len(sys.argv) > 1 else '_site'), VERSION_ACTIVOS, posts, [c[2] for c in CATEGORIAS])
    if errores:
        print('\n'.join(errores), file=sys.stderr)
        return 1
    print('Sitio construido verificado: artículos, categorías, novedades, curso principal, versiones y exclusión de fuentes.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
