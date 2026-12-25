#!/usr/bin/env python3
"""Comprueba el sitio construido antes de subir el artefacto a Pages."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

try:
    from sin_tienda import documento, retirada
except ModuleNotFoundError:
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


def auditar_componentes_comunes(html):
    """Devuelve restos comerciales hallados solo en cabecera, menú o pie."""
    componentes = []
    for patron in (
        r'<header\b[\s\S]*?</header>',
        r'<nav\b[^>]*id="site-nav"[^>]*>[\s\S]*?</nav>',
        r'<footer\b[\s\S]*?</footer>',
    ):
        componentes.extend(m.group(0) for m in re.finditer(patron, html, re.I))
    errores = []
    for bloque in componentes:
        if re.search(r'href=["\'][^"\']*(?:afiliados|ebooks|tienda|comparativas|condiciones-(?:venta|afiliados)|amazon|amzn)', bloque, re.I):
            errores.append('enlace a afiliados, ebooks o tienda')
        if re.search(r'\b(?:Afiliados|Ebooks|Tienda|Guías en PDF|Condiciones de venta|Condiciones de afiliados|Amazon|Comparativas con vídeo|Ropa y regalos)\b', bloque, re.I):
            errores.append('texto de promoción comercial en componente común')
    if re.search(r'<footer\b[\s\S]*?mailto:ventas@granjarentable\.com[\s\S]*?</footer>', html, re.I):
        errores.append('correo de ventas en pie común')
    return sorted(set(errores))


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
    for pagina in destino.rglob('*.html'):
        rel = pagina.relative_to(destino).as_posix()
        texto = pagina.read_text(encoding='utf-8')
        errores.extend(f'{rel}: componente común no limpio ({problema})'
                       for problema in auditar_componentes_comunes(texto))
        for tipo, url in documento(rel, texto).enlaces:
            errores.append(f'{rel}: destino retirado ({tipo}): {url}')
    sitemap = destino / 'sitemap.xml'
    if sitemap.is_file():
        urls = [u.text or '' for u in ElementTree.parse(sitemap).findall('.//{*}loc')]
        if len(urls) != len(set(urls)):
            errores.append('El sitemap contiene URL duplicadas.')
        errores.extend('Destino retirado en sitemap: ' + u for u in urls if retirada(urlsplit(u).path))
    else:
        errores.append('Falta el sitemap en el sitio construido.')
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
    return errores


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
