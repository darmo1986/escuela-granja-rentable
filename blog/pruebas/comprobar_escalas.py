"""Verifica los ejemplos y la navegación de las dos guías, sin escribir en el sitio."""
from collections import Counter
from decimal import Decimal
import os
from xml.etree import ElementTree as ET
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
        self.estructura = Counter()
        self.contenido = self.cabeza = False
        self.celda = self.tabla = None
        self.titulo = False
        self.feed((RAIZ / CARPETA / archivo).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        datos = dict(attrs)
        if "id" in datos:
            self.ids.append(datos["id"])
        if tag == "head":
            self.cabeza = True
        if tag == "main":
            self.contenido = True
        if tag in {"header", "main", "footer", "h1"}:
            self.estructura[tag] += 1
        for clase in set(datos.get("class", "").split()) & {"top", "foot", "brand", "nav-toggle"}:
            self.estructura[clase] += 1
        if tag == "script":
            src = urlsplit(datos.get("src", "")).path
            if src.endswith(("/js/boot.js", "/js/config.js", "/js/app.js", "/js/site.js")):
                self.estructura[Path(src).name] += 1
                if self.cabeza:
                    self.estructura["head:" + Path(src).name] += 1
        if tag == "link" and urlsplit(datos.get("href", "")).path.endswith("/css/estilo.css"):
            self.estructura["estilo.css"] += 1
        if tag == "a" and self.contenido:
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

    def handle_comment(self, data):
        self.estructura[data.strip()] += 1

    def handle_endtag(self, tag):
        if tag == "head":
            self.cabeza = False
        if tag == "main":
            self.contenido = False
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
    archivos = ("index.html", "gallinas-ponedoras.html", "pollos-engorde.html", "codornices.html")

    def test_navegacion(self):
        for archivo in self.archivos:
            m = Modulo(archivo)
            self.assertEqual(len(m.ids), len(set(m.ids)))
            self.assertEqual(m.canonicas, [SITIO + CARPETA + "/" + archivo])
            self.assertEqual(len(m.titulos), 1)
            self.assertTrue(0 < len(m.titulos[0]) <= 60)
            self.assertEqual(len(m.descripciones), 1)
            self.assertTrue(0 < len(m.descripciones[0]) <= 150)
            self.assertEqual(m.robots, ["noindex,follow"])
            self.assertIn("/guias.html", m.enlaces)
            self.assertEqual(m.ids.count("site-nav"), 1)
            for marca in ("header", "top", "main", "foot", "footer", "brand", "nav-toggle", "h1",
                          "boot.js", "head:boot.js", "config.js", "app.js", "site.js", "estilo.css",
                          "menu:inicio", "menu:fin", "pie-sitio:inicio", "pie-sitio:fin"):
                self.assertEqual(m.estructura[marca], 1, (archivo, marca))
            for href in m.enlaces:
                url = urlsplit(href)
                if href.startswith("#"):
                    self.assertIn(url.fragment, m.ids)
                elif url.scheme:
                    self.assertEqual(url.scheme, "https")
                else:
                    self.assertTrue(href.startswith("/"), href)
            self.assertIn("/normativa-avicola/index.html", m.enlaces)

    @unittest.skipUnless(os.environ.get("GR_INTEGRADA") == "1", "Requiere Guías y XML generados en conjunto")
    def test_guias_y_sitemap(self):
        class Guias(HTMLParser):
            def handle_starttag(self, tag, attrs):
                datos = dict(attrs)
                if tag == "a" and "data-guide" in datos:
                    enlaces.append(datos["href"].lstrip("/"))

        enlaces = []
        guias = Guias()
        guias.feed((RAIZ / "guias.html").read_text(encoding="utf-8"))
        guias.close()
        urls = [e.text for e in ET.parse(RAIZ / "sitemap.xml").iterfind(".//{*}loc")]
        for archivo in self.archivos:
            destino = f"{CARPETA}/{archivo}"
            self.assertEqual(enlaces.count(destino), 0, destino)
            self.assertEqual(urls.count(SITIO + destino), 0, destino)
        self.assertNotIn(SITIO + CARPETA + "/", urls)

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
