#!/usr/bin/env python3
"""Comprueba la página publicada por el generador sin tocar el árbol."""
import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SLUG = "forraje-hidroponico-gallinas.html"
RUTA = "blog/" + SLUG
CANONICAL = "https://granjarentable.com/" + RUTA

spec = importlib.util.spec_from_file_location("generar", RAIZ / "blog" / "generar.py")
generar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generar)


class ForrajeHidroponico(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        errores, cls.archivos, _ = generar.planificar(RAIZ)
        if errores:
            raise AssertionError(errores)

    def test_articulo_canonico_con_todas_las_semillas(self):
        pagina = self.archivos[RUTA]
        self.assertIn(f'<link rel="canonical" href="{CANONICAL}">', pagina)
        self.assertEqual(re.findall(r"<tr><td>(\d+)</td><td>[^<]+</td>", pagina),
                         [str(n) for n in range(1, 11)])
        self.assertIn("creado con ayuda de IA", pagina)
        self.assertIn("www.youtube.com/watch?v=3MEgWi-09Uo", pagina)
        self.assertIn("www.youtube.com/shorts/21jTTDNSjeE", pagina)

    def test_descubrible_desde_sitemap_y_enlaces_internos(self):
        urlset = ET.fromstring(self.archivos["sitemap.xml"])
        locs = [x.text for x in urlset.findall(".//{*}loc")]
        self.assertEqual(locs.count(CANONICAL), 1)
        self.assertIn(f'href="/{RUTA}"', self.archivos["blog/alimentacion.html"])
        self.assertIn(f'href="{SLUG}"', self.archivos["blog/alimentacion-gallinas-ponedoras.html"])
        recursos = (RAIZ / "youtube" / "alimentacion.html").read_text(encoding="utf-8")
        self.assertIn(f'href="../{RUTA}"', recursos)
        self.assertIn("www.youtube.com/shorts/f42A6loX5hk",
                      self.archivos["blog/nidos-gallinas-ponedoras.html"])


if __name__ == "__main__":
    unittest.main()
