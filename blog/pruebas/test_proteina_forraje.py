#!/usr/bin/env python3
"""Las guías de proteína y forraje salen del generador con SEO, fuentes y nota legal."""
import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SLUGS = (
    "proteina",
    "grillo-domestico-acheta",
    "mosca-soldado-negra",
    "cucaracha-dubia",
    "gusano-de-la-harina",
    "supergusano-zophobas",
    "lombriz-roja-californiana",
    "larva-mosca-domestica",
    "langosta-migratoria",
    "azolla-aves",
    "lenteja-de-agua-lemna",
    "moringa-para-aves",
    "forraje-verde-hidroponico",
)
UTM = "utm_source=web&amp;utm_medium=guia&amp;utm_campaign=proteina"

spec = importlib.util.spec_from_file_location("generar", RAIZ / "blog" / "generar.py")
generar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generar)


class ProteinaForraje(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        errores, cls.archivos, _ = generar.planificar(RAIZ)
        if errores:
            raise AssertionError(errores)

    def test_trece_paginas_con_seo_faq_y_cta(self):
        for slug in SLUGS:
            pagina = self.archivos[f"blog/{slug}.html"]
            canonical = f"https://granjarentable.com/blog/{slug}.html"
            self.assertIn(f'<link rel="canonical" href="{canonical}">', pagina)
            titulo = re.search(r"<title>(.*?)</title>", pagina).group(1)
            self.assertLessEqual(len(titulo), 60, slug)
            descripcion = re.search(r'<meta name="description" content="(.*?)">', pagina).group(1)
            self.assertLessEqual(len(descripcion), 155, slug)
            self.assertIn('"@type":"FAQPage"', pagina)
            self.assertIn('"@type":"BreadcrumbList"', pagina)
            self.assertIn('property="og:title"', pagina)
            self.assertIn(UTM + "#guia-empezar", pagina)
            self.assertIn(UTM + "#alimenta-ponedoras", pagina)
            self.assertIn("Wikimedia Commons", pagina)
            self.assertNotIn("creado con ayuda de IA", pagina)
            cierre = re.search(
                r"Si quieres ordenar la ración completa.*?</p>", pagina, re.S)
            self.assertIsNotNone(cierre, slug)
            self.assertNotIn("USD", cierre.group(0))
            self.assertNotIn("€", cierre.group(0))

    def test_nota_legal_y_especies(self):
        for slug in SLUGS:
            if slug == "proteina":
                continue
            pagina = self.archivos[f"blog/{slug}.html"]
            self.assertIn("Nota legal", pagina, slug)
            self.assertIn("2017/893", pagina, slug)
        self.assertIn("no la liberes", self.archivos["blog/cucaracha-dubia.html"].lower())
        self.assertIn("Catálogo", self.archivos["blog/azolla-aves.html"])
        self.assertIn("En España no se cultiva", self.archivos["blog/azolla-aves.html"])
        self.assertIn("Lemna minuta", self.archivos["blog/lenteja-de-agua-lemna.html"])
        self.assertIn("Lemna valdiviana", self.archivos["blog/lenteja-de-agua-lemna.html"])
        self.assertIn("Lemna minor", self.archivos["blog/lenteja-de-agua-lemna.html"])
        self.assertIn("restos de cocina, incluidos los domésticos", self.archivos["blog/grillo-domestico-acheta.html"])
        self.assertIn("sanidad vegetal", self.archivos["blog/langosta-migratoria.html"])
        for slug in ("cucaracha-dubia", "supergusano-zophobas", "langosta-migratoria"):
            pagina = self.archivos[f"blog/{slug}.html"]
            self.assertIn("PAFF", pagina, slug)
            self.assertIn("viva", pagina.lower(), slug)
            self.assertIn("harina", pagina.lower(), slug)
        self.assertNotIn("No autoriza insectos vivos", self.archivos["blog/grillo-domestico-acheta.html"])
        self.assertIn("forraje-hidroponico-gallinas.html", self.archivos["blog/forraje-verde-hidroponico.html"])
        self.assertIn("www.youtube.com/watch?v=3MEgWi-09Uo", self.archivos["blog/forraje-verde-hidroponico.html"])

    def test_consejos_de_alimentacion_coherentes(self):
        for slug in SLUGS[1:]:
            pagina = self.archivos[f"blog/{slug}.html"]
            self.assertNotIn("El seco solo vale si se secó limpio", pagina, slug)
            self.assertNotIn("El vivo va en un recipiente liso", pagina, slug)
        grillo = self.archivos["blog/grillo-domestico-acheta.html"]
        self.assertIn("preguntas 9 y 10 del MAPA", grillo)
        self.assertIn("aunque los huevos o la carne sean para casa", grillo)
        ajo = self.archivos["blog/ajo-cebolla-gallinas-limites.html"]
        self.assertIn("betterhealth.vic.gov.au", ajo)
        self.assertIn("10.1186/s42269-019-0061-6", ajo)
        self.assertNotIn("un diente machacado por bebedero", ajo)
        self.assertIn("¿Pueden comer las gallinas ajo y cebolla?", self.archivos["index.html"])

    def test_sitemap_menu_y_articulos_de_alimentacion(self):
        urlset = ET.fromstring(self.archivos["sitemap.xml"])
        locs = [x.text for x in urlset.findall(".//{*}loc")]
        for slug in SLUGS:
            self.assertEqual(locs.count(f"https://granjarentable.com/blog/{slug}.html"), 1, slug)
        self.assertIn('href="blog/proteina.html"', self.archivos["index.html"])
        self.assertIn('href="blog/proteina.html"', self.archivos["guias.html"])
        self.assertIn('href="proteina.html"', self.archivos["blog/alimentacion-gallinas-ponedoras.html"])
        self.assertIn('href="proteina.html"', self.archivos["blog/alimentacion-pollos-engorde-fases.html"])
        self.assertIn('href="proteina.html"', self.archivos["blog/codornices-alimentacion-por-etapas.html"])
        self.assertIn('href="proteina.html"', self.archivos["blog/forraje-hidroponico-gallinas.html"])
        self.assertIn('href="../blog/proteina.html"', (RAIZ / "youtube" / "alimentacion.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
