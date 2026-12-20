#!/usr/bin/env python3
"""Pruebas del sitemap reconstruido desde el HTML final de Jekyll."""
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "blog"))
import construir_sitemap_publicado as sitemap  # noqa: E402

NS = {"sm": sitemap.NS}


class SitemapPublicado(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.site = Path(self.tmp.name)
        self._pagina("index.html", "https://granjarentable.com/", '<h1>Inicio</h1>')
        self._pagina("blog/nueva.html", "https://granjarentable.com/blog/nueva.html", "<h1>Artículo</h1>")
        self._pagina("razas/ponedoras/index.html", "https://granjarentable.com/razas/ponedoras/", "<h1>Ficha</h1>")
        self._pagina("ayudas-avicultura/espana/index.html", "https://granjarentable.com/ayudas-avicultura/espana/", "<h1>Ayudas</h1>")
        self._pagina("sin-canonical.html", None, "<h1>Contenido sin canonical explícito</h1>")
        self._pagina("alias-articulo.html", "https://granjarentable.com/blog/nueva.html", "<h1>Alias</h1>")
        self._pagina("privado.html", "https://granjarentable.com/privado.html", '<meta name="robots" content="noindex,follow">')
        self._pagina("bot-noindex.html", "https://granjarentable.com/bot-noindex.html", '<meta name="googlebot" content="noindex">')
        self._pagina("redirigida.html", "https://granjarentable.com/redirigida.html", '<meta http-equiv="refresh" content="0;url=/blog/nueva.html">')
        self._pagina("externa.html", "https://example.org/canonica", "<h1>Canonical externo</h1>")
        self._pagina("404.html", None, "<h1>No encontrado</h1>")
        (self.site / "sitemap.xml").write_text(
            '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            '<url><loc>https://granjarentable.com/</loc><lastmod>2026-12-20</lastmod></url>'
            '<url><loc>https://granjarentable.com/borrada.html</loc><lastmod>2026-12-19</lastmod></url>'
            '</urlset>', encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def _pagina(self, rel, canonical, contenido):
        pagina = self.site / rel
        pagina.parent.mkdir(parents=True, exist_ok=True)
        enlace = f'<link rel="canonical" href="{canonical}">' if canonical else ""
        pagina.write_text(f"<!doctype html><html><head>{enlace}</head><body>{contenido}</body></html>", encoding="utf-8")

    def _urls(self):
        root = ET.parse(self.site / "sitemap.xml").getroot()
        return [n.findtext("sm:loc", namespaces=NS) for n in root.findall("sm:url", NS)]

    def test_incluye_todas_las_paginas_indexables_y_preserva_lastmod_sin_inventar(self):
        cantidad = sitemap.construir_sitemap(self.site)
        esperadas = {
            "https://granjarentable.com/",
            "https://granjarentable.com/blog/nueva.html",
            "https://granjarentable.com/razas/ponedoras/",
            "https://granjarentable.com/ayudas-avicultura/espana/",
            "https://granjarentable.com/sin-canonical.html",
        }
        self.assertEqual(cantidad, len(esperadas))
        self.assertEqual(set(self._urls()), esperadas)
        xml = ET.parse(self.site / "sitemap.xml").getroot()
        fechas = {
            n.findtext("sm:loc", namespaces=NS): n.findtext("sm:lastmod", namespaces=NS)
            for n in xml.findall("sm:url", NS)
        }
        self.assertEqual(fechas["https://granjarentable.com/"], "2026-12-20")
        self.assertIsNone(fechas["https://granjarentable.com/blog/nueva.html"])
        self.assertEqual(sitemap.validar_sitemap(self.site), [])
        primero = (self.site / "sitemap.xml").read_bytes()
        sitemap.construir_sitemap(self.site)
        self.assertEqual((self.site / "sitemap.xml").read_bytes(), primero)

    def test_verificador_detecta_urls_omitidas_y_sobrantes(self):
        sitemap.construir_sitemap(self.site)
        root = ET.parse(self.site / "sitemap.xml").getroot()
        for nodo in list(root):
            loc = nodo.findtext("sm:loc", namespaces=NS)
            if loc == "https://granjarentable.com/blog/nueva.html":
                root.remove(nodo)
        extra = ET.SubElement(root, f"{{{sitemap.NS}}}url")
        ET.SubElement(extra, f"{{{sitemap.NS}}}loc").text = "https://granjarentable.com/privado.html"
        ET.ElementTree(root).write(self.site / "sitemap.xml", encoding="utf-8", xml_declaration=True)
        errores = sitemap.validar_sitemap(self.site)
        self.assertTrue(any("Faltan páginas" in e and "/blog/nueva.html" in e for e in errores))
        self.assertTrue(any("sin página publicada/indexable" in e and "/privado.html" in e for e in errores))

    def test_falla_si_un_canonical_local_no_tiene_destino(self):
        self._pagina("canonical-roto.html", "https://granjarentable.com/no-existe/", "<h1>Rota</h1>")
        with self.assertRaisesRegex(ValueError, "sin destino HTML publicado"):
            sitemap.urls_publicadas(self.site)

    def test_falla_si_hay_canonicals_duplicados(self):
        pagina = self.site / "blog/nueva.html"
        pagina.write_text(
            '<link rel="canonical" href="https://granjarentable.com/blog/nueva.html">'
            '<link rel="canonical" href="https://granjarentable.com/otra.html">', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Más de un canonical"):
            sitemap.urls_publicadas(self.site)


if __name__ == "__main__":
    unittest.main()
