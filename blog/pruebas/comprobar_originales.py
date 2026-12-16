"""Revisión local de los diez borradores de diciembre, sin escribir páginas ni activar el blog."""
import sys
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "blog"))
import generar as g

GRUPOS = {
    "pollos": ("cierre-lote-pollos-salidas-parciales", "consumo-agua-pollos-contador-fugas",
               "energia-metabolizable-piensos-pollos-engorde"),
    "codornices": ("codorniz-japonesa-comparar-tandas-incubacion",
                   "codorniz-japonesa-peso-engorde", "codorniz-japonesa-puesta-hembra-dia"),
    "gallinas": ("lisina-metionina-consumo-ponedoras", "masa-huevo-conversion-kilo-docena",
                 "resistencia-cascara-roturas-recogida", "ventana-nacimiento-pollitos-gallina"),
}


class Cuerpo(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tablas, self.enlaces = 0, []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.tablas += 1
        if tag == 'a' and dict(attrs).get('href'):
            self.enlaces.append(dict(attrs)['href'])


class Originales(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        posts, errores = g.cargar_posts(RAIZ, False)
        if errores:
            raise AssertionError(errores)
        cls.actas = "\n".join(f.read_text(encoding="utf-8") for f in (RAIZ / "_documentacion").glob("fuentes-posts-*.md"))
        cls.posts = {p["slug"]: p for p in posts}
        cls.publicos = {p["slug"] for p in posts if p["publicar"] and not p["noindex"]}

    def test_vista_previa_sin_publicidad(self):
        errores, archivos, _ = g.planificar(RAIZ, incluir_borradores=True)
        self.assertFalse(errores, errores)
        for grupo in GRUPOS.values():
            for slug in grupo:
                with self.subTest(slug=slug):
                    url = g.url_post(slug)
                    h = archivos[url.lstrip("/")]
                    self.assertIn('name="robots" content="noindex,follow"', h)
                    self.assertIn('<main id="contenido" tabindex="-1" style="scroll-margin-top:8rem">', h)
                    for bloque in ('data-anuncio-tercio', 'data-anuncios-arriba', 'data-banner-ebook', 'rel="sponsored', 'adsbygoogle'):
                        self.assertNotIn(bloque, h)
                    self.assertNotIn(url, archivos["sitemap.xml"])
                    self.assertNotIn(url, archivos["blog/index.html"])
                    self.assertNotRegex(h, r"banner-amazon|amazon\.com|amzn\.to|data-anuncio-tercio|data-ad-slot|adsbygoogle|sponsored")

    def test_fuentes_fotos_y_lecturas(self):
        articulos = tablas = enlaces = relacionados = 0
        for especie, grupo in GRUPOS.items():
            for slug in grupo:
                with self.subTest(slug=slug):
                    p = self.posts[slug]
                    self.assertTrue(p["borrador"])
                    self.assertTrue(p["noindex"])
                    self.assertFalse((RAIZ / "blog" / (slug + ".html")).exists(), slug)
                    self.assertNotIn(g.url_post(slug), (RAIZ / "sitemap.xml").read_text(encoding="utf-8"))
                    self.assertFalse(p["publicar"])
                    self.assertEqual(p["autor"], "Granja Rentable")
                    self.assertEqual(p["especies"], [especie])
                    self.assertTrue(p["temas"] and p["nivel"])
                    self.assertGreaterEqual(len(p["fuentes"]), 2)
                    self.assertIn("creativecommons.org/licenses/", p["imagen_credito_html"])
                    self.assertTrue(p["imagen"] and p["imagen_og"] and p["imagen_alt"])
                    self.assertEqual(len(p["relacionados"]), 3)
                    self.assertTrue(set(p["relacionados"]) <= self.publicos)
                    cuerpo = Cuerpo(p["html"])
                    self.assertGreaterEqual(cuerpo.tablas, 1)
                    externos = set()
                    for destino in cuerpo.enlaces:
                        url = urlsplit(urljoin(g.SITIO + g.url_post(slug), destino))
                        if url.hostname != urlsplit(g.SITIO).hostname:
                            self.assertEqual(url.scheme, "https")
                            self.assertIn("](" + url.geturl() + ")", self.actas, slug)
                            externos.add(url.geturl())
                        elif url.path.startswith("/blog/") and url.path.endswith(".html"):
                            self.assertIn(Path(unquote(url.path)).stem, self.publicos)
                    self.assertGreaterEqual(len(externos), 2)
                    articulos += 1
                    enlaces += len(externos)
                    tablas += cuerpo.tablas
                    relacionados += len(p["relacionados"])
        self.assertEqual(articulos, 10)
        print(f"{articulos} originales en borrador, {tablas} tablas, {enlaces} enlaces externos en los cuerpos y {relacionados} relacionados públicos.")


if __name__ == "__main__":
    unittest.main()
