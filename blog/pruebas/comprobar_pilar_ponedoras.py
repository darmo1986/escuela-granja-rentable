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
        # El registro editorial de #652 puede conocer la ruta. Ningún enlace, índice ni ficha pública debe exponerla.
        for entrada in ["guias.html", "sitemap.xml", "index.html", "blog/index.html"]:
            f = RAIZ / entrada
            if f.exists():
                self.assertFalse("granja-avicola-escalas/" in f.read_text(), entrada)
        for f in (RAIZ / "blog").glob("*.html"):
            self.assertFalse("granja-avicola-escalas/" in f.read_text(), f.name)

    def test_especies_disponibles_y_retorno(self):
        m = Modulo(PILAR)
        for destino in [GALLINAS, "pollos-engorde.html", "codornices.html"]:
            self.assertIn(f"/{CARPETA}/{destino}", m.enlaces)
            self.assertTrue((RAIZ / CARPETA / destino).is_file())
            pagina = Modulo(destino)
            self.assertIn(f"/{CARPETA}/{PILAR}", pagina.enlaces)
            self.assertEqual(pagina.robots, ["noindex,follow"])

    def test_equipos_y_capacidad_ponedoras(self):
        filas = Modulo(GALLINAS).tablas['tabla-equipos'][1:]
        self.assertEqual([cantidad(f[0]) for f in filas], [500, 5000, 20000])
        for plazas, comedero, continuo, boquillas, capacidad in filas:
            n = int(cantidad(plazas))
            self.assertEqual(cantidad(comedero, ' m'), n * Decimal('0.10'))
            self.assertEqual(cantidad(continuo, ' m'), n * Decimal('0.025'))
            self.assertEqual(cantidad(boquillas), (n + 9) // 10)
            self.assertEqual(cantidad(capacidad, ' UGM'), n * Decimal('0.005'))

    def test_registros_por_fase(self):
        filas = Modulo('pollos-engorde.html').tablas['tabla-fases'][1:]
        self.assertEqual([f[0] for f in filas], ['Antes de la llegada', 'Arranque',
                                              'Crecimiento', 'Acabado y salida'])
        for fila in filas:
            self.assertEqual(len(fila), 3)
            self.assertTrue(all(fila))

    def test_agua_ross_ejemplo_de_un_dia(self):
        pagina = (RAIZ / CARPETA / 'pollos-engorde.html').read_text()
        self.assertIn('1.500 kg de pienso en un día a 21 °C', pagina)
        self.assertIn('1,6 a 1,8 litros de agua por kg', pagina)
        litros = [format(int(1500 * Decimal(v)), ',').replace(',', '.') for v in ('1.6', '1.8')]
        self.assertIn(f'de {litros[0]} a {litros[1]} litros', pagina)

    def test_bano_de_polvo_por_recinto(self):
        pagina = (RAIZ / CARPETA / 'codornices.html').read_text()
        suelo = Modulo('codornices.html').tablas['tabla-suelo'][1]
        total = 20 * max(25 * 32, 1155) / Decimal(10000)
        diferencia = total - cantidad(suelo[-1], ' m²')
        for v in [total, diferencia]:
            self.assertIn(str(v).replace('.', ',') + ' m²', pagina)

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
