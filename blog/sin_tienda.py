"""Retirada reversible del escaparate en la salida pública; no altera fuentes editoriales."""
import re
from html.parser import HTMLParser
from urllib.parse import parse_qs, unquote, urljoin, urlsplit

SITIO = 'https://granjarentable.com'
HOSTS = {'granjarentable.com', 'www.granjarentable.com'}
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
FORMAS = {'href', 'action', 'data-href', 'data-url', 'data-destino'}
BLOQUES = set('gr-amazon-banner banner-amazon gr-merch-slide gr-shop-slide gr-merch-shortcut gr-shop-link gr-ventas-busqueda gr-ventas-categorias gr-ventas-comprar-rapido gr-ventas-aviso'.split())


def retirada(path):
    ruta = unquote(path).strip('/')
    return (ruta.split('/')[0] in {'tienda', 'comparativas'}
            or ruta == 'recomendados.html'
            or ruta in {'afiliados.html', 'afiliados-condiciones.html'})


def clase_destino(rel, url):
    u = urlsplit(urljoin(f'{SITIO}/{rel}', url))
    host = u.hostname or ''
    if host in HOSTS and (retirada(u.path) or u.path == "/tienda.html"):
        return 'tienda interna'
    if host == 'granjarentable-shop.fourthwall.com':
        return 'merchandising'
    if host in {'amzn.to', 'amzn.eu', 'a.co'}:
        return 'Amazon'
    if re.search(r'(?:^|\.)amazon\.(?:com(?:\.[a-z]{2})?|[a-z]{2}|co\.[a-z]{2})$', host):
        if u.path.startswith(('/dp/', '/gp/', '/product-reviews/', '/s/')) or 'tag' in parse_qs(u.query):
            return 'Amazon'
    return ''


class Documento(HTMLParser):
    def __init__(self, rel, html):
        super().__init__(convert_charrefs=False)
        self.rel, self.html = rel, html
        self.offsets = [0] + [m.end() for m in re.finditer('\n', html)]
        self.pila = []
        self.cortes = []
        self.enlaces = []
        self.razas = None

    def pos(self):
        fila, columna = self.getpos()
        return self.offsets[fila - 1] + columna

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs, True)

    def handle_starttag(self, tag, attrs, autocierre=False):
        a = dict(attrs)
        cls = set((a.get('class') or '').split())
        pos = self.pos()
        fin = pos + len(self.get_starttag_text())
        destinos = [(k, v) for k, v in attrs if k in FORMAS and v and clase_destino(self.rel, v)]
        self.enlaces.extend((clase_destino(self.rel, v), v) for _, v in destinos)
        quitar = (
            bool(cls & BLOQUES)
            or ('gr-ventas-cabecera' in cls and 'gr-ventas-cabecera-ebooks' not in cls)
            or ('gr-ventas-carril' in cls and 'gr-ventas-carril-ebooks' not in cls)
            or 'data-banner-amazon' in a
            or (tag == 'p' and 'data-ficha' in a and 'Enlace de afiliado' in self.html[fin:self.html.find('</p>', fin)])
            or a.get('aria-label') in {'Mostrar merchandising', 'Mostrar la tienda Amazon'}
            or (tag == 'form' and bool(destinos))
        )
        if tag == 'a' and destinos:
            literal = self.html[fin:self.html.find('</a>', fin)]
            texto = ' '.join(re.sub(r'<[^>]*>', '', literal).split()).lower()
            clase_inutil = bool(cls & {'gr-path', 'gr-venta-card', 'btn', 'gr-cta'})
            solo_comercio = (re.search(r'^(?:(?:ver|ir a|explorar|abrir|visitar) (?:el |la |nuestra )?)?(?:tienda|amazon|ropa y regalos|comparar productos|comprar\b)', texto)
                             or re.search(r'^ver (?:en (?:la )?tienda|en amazon|(?:el )?precio)', texto))
            modo = 'bloque' if quitar or clase_inutil or solo_comercio else 'texto'
        elif quitar:
            modo = 'bloque'
        elif destinos:
            modo = 'atributos'
        elif self.rel == 'comparativas.html' and a.get('id') == 'comparativas-razas':
            modo = 'razas'
        else:
            modo = ''
        if modo == 'atributos':
            texto = self.get_starttag_text()
            for k, _ in destinos:
                texto = re.sub(r'\s+' + re.escape(k) + r'''\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)''', '', texto, flags=re.I)
            self.cortes.append((pos, fin, texto))
        if tag not in VOID and not autocierre:
            self.pila.append((tag, pos, fin, modo))
        elif modo == 'bloque':
            self.cortes.append((pos, fin, ''))

    def handle_endtag(self, tag):
        for i in range(len(self.pila) - 1, -1, -1):
            t, ini, abre, modo = self.pila[i]
            if t == tag:
                del self.pila[i:]
                pos = self.pos()
                fin = self.html.index('>', pos) + 1
                if modo == 'bloque':
                    self.cortes.append((ini, fin, ''))
                elif modo == 'texto':
                    self.cortes += [(ini, abre, ''), (pos, fin, '')]
                elif modo == 'razas':
                    self.razas = self.html[ini:fin]
                break

    def salida(self):
        if self.rel == 'comparativas.html' and self.razas:
            cabecera = (
                '\n<nav class="crumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> '
                '<span aria-hidden="true">›</span> <span aria-current="page">Comparativas de razas de gallinas</span></nav>'
                '\n<h1>Comparativas de razas de gallinas</h1>\n'
            )
            self.cortes = [(m.start(1), m.end(1), cabecera + self.razas + '\n')
                           for m in re.finditer(r'<main\b[^>]*>([\s\S]*?)</main>', self.html)]
            # Mantener una sola denominación editorial y el ancla histórica.
            self.cortes += [(m.start(1), m.end(1), 'Comparativas de razas de gallinas | Granja Rentable')
                            for m in re.finditer(r'<title>(.*?)</title>', self.html)]
        fin = 0
        piezas = []
        for ini, hasta, valor in sorted(self.cortes, key=lambda x: (x[0], -x[1])):
            if ini < fin:
                continue
            piezas += [self.html[fin:ini], valor]
            fin = hasta
        piezas.append(self.html[fin:])
        return ''.join(piezas)


def documento(rel, html):
    lector = Documento(rel, html)
    lector.feed(html)
    lector.close()
    return lector


def limpiar(rel, html):
    salida = documento(rel, html).salida()
    if rel == '404.html':
        salida = re.sub(r'<li>\s*: busca por nombre o categoría\.</li>',
                        '<li><a href="/ebooks/">Guías en PDF</a>: consulta las guías propias.</li>'
                        '<li><a href="/guias.html">Guías prácticas</a>: elige una lectura por tema.</li>', salida)
        # Una 404 puede servirse en una ruta de cualquier profundidad.
        salida = re.sub(r'''\b(href|src|action)=(["'])(?![/#]|[a-z][a-z0-9+.-]*:)([^"']+)\2''',
                        lambda m: f'{m[1]}={m[2]}/{m[3]}{m[2]}', salida, flags=re.I)
    if rel == 'comparativas.html':
        # Reaplicar la retirada a cabecera y pie tras reconstruir el cuerpo editorial.
        salida = documento('comparativas-editorial.html', salida).salida()
        titulo = 'Comparativas de razas de gallinas | Granja Rentable'
        resumen = 'Compara razas de gallinas por clima, doble propósito, tamaño del patio y color del huevo.'
        for campo, valor in [('description', resumen), ('og:description', resumen),
                             ('twitter:description', resumen), ('og:title', titulo), ('twitter:title', titulo)]:
            salida = re.sub(r'(<meta (?:name|property)="' + campo + r'" content=")[^"]*',
                            lambda m: m[1] + valor, salida)
    # El programa de afiliados ya no se publica: fuera también el resto de
    # elementos de lista que solo llevaban su enlace (ya desenlazados arriba).
    salida = re.sub(r'\n?[ \t]*<li>\s*(?:Afiliados|Condiciones de afiliados)\s*</li>', '', salida)
    salida = re.sub(r'<(p|li)>\s*</\1>', '', salida)
    return salida
