"""Verificación estática del pilar y el ejemplo de ponedoras en borrador."""
from decimal import Decimal
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET
from comprobar_escalas import Modulo, cantidad, CARPETA, SITIO, RAIZ

PILAR = "index.html"
GALLINAS = "gallinas-ponedoras.html"
NS = "{http://www.w3.org/2000/svg}"
ETIQUETAS = {
    "svg": "width height viewBox role aria-labelledby",
    "title": "id", "desc": "id",
    "rect": "x y width height fill stroke stroke-width",
    "text": "x y font-family font-size font-weight",
    "g": "font-family font-size text-anchor",
}

class PilarPonedoras(unittest.TestCase):
    def test_paginas_aisladas(self):
        for archivo in [PILAR, GALLINAS]:
            with self.subTest(archivo=archivo):
                m = Modulo(archivo)
                self.assertEqual(m.canonicas, [SITIO + CARPETA + "/" + archivo])
                self.assertEqual(m.robots, ["noindex,follow"])
                self.assertEqual(len(m.ids), len(set(m.ids)))
                self.assertEqual(len(m.titulos), 1)
                self.assertLessEqual(len(m.titulos[0]), 60)
                self.assertEqual(len(m.descripciones), 1)
                self.assertLessEqual(len(m.descripciones[0]), 150)
                for enlace in m.enlaces:
                    if enlace.startswith("#"):
                        self.assertIn(enlace[1:], m.ids)
                    else:
                        self.assertTrue(enlace.startswith(("/", "https://")), enlace)
        for entrada in ["guias.html", "sitemap.xml", "blog/generar.py"]:
            f = RAIZ / entrada
            if f.exists():
                self.assertNotIn("granja-avicola-escalas/", f.read_text())

    def test_especies_disponibles_y_retorno(self):
        m = Modulo(PILAR)
        for destino in [GALLINAS, "pollos-engorde.html", "codornices.html"]:
            self.assertIn(f"/{CARPETA}/{destino}", m.enlaces)
            self.assertTrue((RAIZ / CARPETA / destino).is_file())
        self.assertIn(f"/{CARPETA}/{PILAR}", Modulo(GALLINAS).enlaces)

    def test_minimos_ponedoras_y_no_redondear_abajo(self):
        filas = Modulo(GALLINAS).tablas['tabla-ponedoras'][1:]
        self.assertEqual([cantidad(f[1]) for f in filas], [500, 5000, 20000])
        for _, aves, interior, parque, nidos, colectivo, aseladero, yacija in filas:
            n = int(cantidad(aves))
            for v, divisor in [(interior, 9), (colectivo, 120)]:
                x = cantidad(v, ' m²')
                self.assertGreaterEqual(divisor * x, n)
                self.assertLess(divisor * (x - Decimal('0.01')), n)
            self.assertEqual(cantidad(parque, ' ha') * 10000, 4 * n)
            self.assertEqual(cantidad(nidos), (n + 6) // 7)
            self.assertEqual(cantidad(aseladero, ' m'), Decimal('0.15') * n)
            self.assertEqual(cantidad(yacija, ' m²'), Decimal('0.025') * n)

    def test_svg_es_geometria_estatica(self):
        contenido = (RAIZ / CARPETA / 'plano-esquema-gallinas-mediana.svg').read_text()
        self.assertNotRegex(contenido, r'<\s*[!?]|(?:href|style|on[a-z]+)\s*=|url\(')
        for elemento in ET.fromstring(contenido).iter():
            self.assertTrue(elemento.tag.startswith(NS))
            nombre = elemento.tag.removeprefix(NS)
            self.assertIn(nombre, ETIQUETAS)
            self.assertLessEqual(set(elemento.attrib), set(ETIQUETAS[nombre].split()))

if __name__ == '__main__':
    unittest.main()
