"""Verifica los ejemplos y la navegación de las dos guías, sin escribir en el sitio."""
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import unittest

RAIZ = Path(__file__).resolve().parents[2]
CARPETA = "granja-avicola-escalas"
SITIO = "https://granjarentable.com/"


class Modulo(HTMLParser):
    def __init__(self, archivo):
        super().__init__()
        self.tablas, self.ids, self.enlaces = {}, [], []
        self.canonicas, self.robots, self.titulos = [], [], []
        self.descripciones = []
        self.celda = self.tabla = None
        self.titulo = False
        self.feed((RAIZ / CARPETA / archivo).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        datos = dict(attrs)
        if "id" in datos:
            self.ids.append(datos["id"])
        if tag == "a":
            self.enlaces.append(datos["href"])
        if tag == "link" and datos.get("rel") == "canonical":
            self.canonicas.append(datos["href"])
        if tag == "meta" and datos.get("name") == "robots":
            self.robots.append(datos["content"])
        if tag == "meta" and datos.get("name") == "description":
            self.descripciones.append(datos["content"])
        if tag == "title" and not self.titulos:
            self.titulo = True
        if tag == "table":
            self.tabla = datos["id"]
            self.tablas[self.tabla] = []
        if tag == "tr" and self.tabla:
            self.tablas[self.tabla].append([])
        if tag in ("td", "th") and self.tabla:
            self.celda = ""

    def handle_data(self, datos):
        if self.titulo:
            self.titulos.append(datos)
        if self.celda is not None:
            self.celda += datos

    def handle_endtag(self, tag):
        if tag == "title":
            self.titulo = False
        if tag in ("td", "th") and self.celda is not None:
            self.tablas[self.tabla][-1].append(self.celda.strip())
            self.celda = None
        if tag == "table":
            self.tabla = None


def cantidad(texto, unidad=""):
    if not texto.endswith(unidad):
        raise ValueError(f"{texto} no lleva la unidad {unidad}")
    return Decimal(texto.removesuffix(unidad).strip().replace(".", "").replace(",", "."))


class Escalas(unittest.TestCase):
    def test_navegacion(self):
        for archivo in ("pollos-engorde.html", "codornices.html"):
            m = Modulo(archivo)
            self.assertEqual(len(m.ids), len(set(m.ids)))
            self.assertEqual(m.canonicas, [SITIO + CARPETA + "/" + archivo])
            self.assertEqual(len(m.titulos), 1)
            self.assertTrue(0 < len(m.titulos[0]) <= 60)
            self.assertEqual(len(m.descripciones), 1)
            self.assertTrue(0 < len(m.descripciones[0]) <= 150)
            self.assertIn(m.robots, (["noindex,follow"], ["index,follow"]))
            for href in m.enlaces:
                url = urlsplit(href)
                if href.startswith("#"):
                    self.assertIn(url.fragment, m.ids)
                elif url.scheme:
                    self.assertEqual(url.scheme, "https")
                else:
                    self.assertTrue(href.startswith("/"), href)
            self.assertIn("/normativa-avicola/index.html", m.enlaces)

    def test_pollos(self):
        filas = Modulo("pollos-engorde.html").tablas["tabla-pollos"][1:]
        self.assertEqual([cantidad(f[1]) for f in filas], [1000, 10000, 30000])
        for _, aves, peso, legal, efsa in filas:
            kg = cantidad(aves) * Decimal("2.5")
            self.assertEqual(cantidad(peso, " kg"), kg)
            for superficie, densidad in ((legal, 33), (efsa, 11)):
                metros = cantidad(superficie, " m²")
                self.assertLess((metros - 1) * densidad, kg)
                self.assertGreaterEqual(metros * densidad, kg)

    def test_codornices(self):
        tablas = Modulo("codornices.html").tablas
        suelo = tablas["tabla-suelo"][1:]
        ugm = tablas["tabla-ugm"][1:]
        self.assertEqual([cantidad(f[1]) for f in suelo], [500, 5000, 20000])
        self.assertEqual([cantidad(f[0]) for f in ugm], [500, 5000, 20000])
        for _, aves, superficie, polvo in suelo:
            self.assertEqual(cantidad(superficie, " m²") * 10000, cantidad(aves) * 581)
            self.assertEqual(cantidad(polvo, " m²") * 10000, cantidad(aves) * 32)
        for plazas, puesta, carne in ugm:
            self.assertEqual(cantidad(puesta, " UGM"), cantidad(plazas) * Decimal("0.0009"))
            self.assertEqual(cantidad(carne, " UGM"), cantidad(plazas) * Decimal("0.0004"))


if __name__ == "__main__":
    unittest.main()
