"""Verifica los cinco originales y, con --integrada, sus enlaces tras generar el blog."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://granjarentable.com'
RUTAS = ['/material-profesional/' + nombre + '.html' for nombre in (
    'alimentacion-automatica', 'clima-de-nave', 'lineas-de-bebederos',
    'recogida-clasificacion-huevos', 'incubacion-por-tandas', 'equipo-codornices',
)] + ['/granja-avicola-escalas/' + nombre + '.html' for nombre in (
    'index', 'gallinas-ponedoras', 'pollos-engorde', 'codornices',
)]


class Lectura(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.pasos = []
        self.ids, self.destinos, self.enlaces, self.actual = [], [], [], []
        self.canonicals, self.robots, self.titulos = [], [], []
        self.tablas, self.leyendas, self.serie = 0, 0, False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids.append(d['id'])
        if tag == 'nav':
            self.serie = d.get('id') == 'serie'
        if tag == 'h1':
            self.titulos.append(tag)
        if tag == 'link' and d.get('rel') == 'canonical':
            self.canonicals.append(d['href'])
        if tag == 'meta' and d.get('name') == 'robots':
            self.robots.append(d['content'])
        if tag == 'meta' and d.get('name') == 'description':
            assert 0 < len(d['content']) <= 150
        if tag == 'a' and d.get('rel') in ('prev', 'next'):
            self.pasos.append((d['rel'], d['href']))
        if tag == 'a' and self.serie and d.get('href') in RUTAS:
            self.enlaces.append(d['href'])
            if d.get('aria-current') == 'page':
                self.actual.append(d['href'])
        if tag == 'table':
            self.tablas += 1
        if tag == 'caption':
            self.leyendas += 1
        if tag == 'td' and self.tablas and 'data-campo' not in d:
            self.leyendas = -100
        if tag in ('link', 'a', 'img'):
            self.destinos.append(d.get('href') or d.get('src', ''))

    def handle_endtag(self, tag):
        if tag == 'nav':
            self.serie = False


def comprobar(integrada):
    locs = {n.text for n in ET.parse(ROOT / "sitemap.xml").findall('.//{*}loc')}
    fuentes = set()
    for ruta in RUTAS if integrada else RUTAS[1:6]:
        pagina = Lectura(ROOT / ruta[1:])
        assert pagina.canonicals == [SITE + ruta] and SITE + ruta not in locs, ruta
        assert len(pagina.titulos) == 1 and pagina.robots == ['noindex,follow'], ruta
        if ruta not in RUTAS[1:6]:
            continue
        n = RUTAS.index(ruta)
        assert pagina.pasos == [('prev', RUTAS[n-1]), ('next', RUTAS[n+1])], ruta
        assert pagina.enlaces == RUTAS and pagina.actual == [ruta], ruta
        assert len(pagina.ids) == len(set(pagina.ids)), ruta
        assert pagina.tablas == pagina.leyendas > 0, ruta
        citas = {d for d in pagina.destinos if d.startswith('https://') and not d.startswith(SITE)}
        assert len(citas) >= 3, ruta
        fuentes.update(citas)
        for href in pagina.destinos:
            assert href.startswith(('/', '#', 'https://')), (ruta, href)
            if href.startswith('#'):
                assert href[1:] in pagina.ids, (ruta, href)
            if integrada and href.startswith('/'):
                url = urlsplit(href)
                destino = ROOT / url.path[1:]
                if destino.is_dir():
                    destino /= 'index.html'
                assert destino.is_file(), (ruta, href)
                if url.fragment:
                    assert url.fragment in Lectura(destino).ids, (ruta, href)
    inventario = (ROOT / '_documentacion/fuentes-equipos-20261216.md').read_text(encoding="utf-8")
    for url in fuentes:
        assert f']({url})' in inventario, ('Fuente sin documentar', url)
    print(f'{len(fuentes)} destinos externos en el inventario de fuentes.')
    print('Cinco originales, tablas, orden y metadatos correctos.' +
          (' Diez guías y destinos internos comprobados.' if integrada else ''))


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--integrada', action='store_true')
    comprobar(args.parse_args().integrada)
