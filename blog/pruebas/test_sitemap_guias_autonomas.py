"""Regresión de inclusión y retirada de guías autónomas en sitemap.xml."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import generar as g


class SitemapGuias(unittest.TestCase):
    def test_ciclo_de_vida(self):
        rel = "normativa-avicola/index.html"
        url = g.SITIO + "/" + rel
        tienda = g.SITIO + "/tienda/"
        otra = url + ".otra"
        base = (f"<urlset><url><loc>{tienda}</loc><lastmod>2026-01-01</lastmod></url>"
                f"<url><loc>{otra}</loc></url></urlset>")
        with TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            ruta = raiz / rel
            ruta.parent.mkdir()

            def preparar(canonical=url, robots="index,follow"):
                ruta.write_text(f'<link rel="canonical" href="{canonical}">'
                                f'<meta name="robots" content="{robots}">', encoding="utf-8")

            def regenerar(texto, cantidad):
                entradas = list(g.entradas_guias_html(raiz, {rel}))
                salida = g.actualizar_sitemap(texto, entradas + entradas)
                xml = ET.fromstring(salida)
                locs = [n.text for n in xml.findall("url/loc")]
                self.assertCountEqual(locs, [tienda, otra] + [url] * cantidad)
                self.assertEqual(xml.findtext(f"url[loc='{tienda}']/lastmod"), "2026-01-01")
                return salida

            preparar()
            primera = regenerar(base, 1)
            segunda = regenerar(primera, 1)
            preparar(robots="noindex,follow")
            regenerar(segunda, 0)
            preparar(canonical=otra)
            regenerar(segunda, 0)
            ruta.unlink()
            regenerar(segunda, 0)

    def test_seccion_del_menu(self):
        self.assertEqual(g.clave_nav("normativa-avicola/index.html"), "guias")
        self.assertEqual(g.clave_nav("granja-avicola-escalas/pollos-engorde.html"), "guias")
        self.assertEqual(g.clave_nav("pollos-engorde.html"), "pollos")

    def test_no_repetir_articulo_generado(self):
        rel = "blog/cuantos-nidales-para-gallinas.html"
        with TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            (raiz / "blog").mkdir()
            (raiz / rel).write_text(f'<link rel="canonical" href="{g.SITIO}/{rel}">', encoding="utf-8")
            self.assertEqual(list(g.entradas_guias_html(raiz, {rel})), [])
            self.assertEqual(list(g.entradas_guias_html(raiz, set())), [(g.SITIO + "/" + rel, None)])


if __name__ == "__main__":
    unittest.main()
