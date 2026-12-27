"""Regresiones del catálogo de pollos y del menú compartido."""
from datetime import date
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "_fuentes" / "pollos" / "construir.py"
SPEC = importlib.util.spec_from_file_location("construir_pollos", RUTA)
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


class CatalogoPollosTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.razas = P.cargar_razas()
        cls.medios = P.medios_de(json.loads(leer(P.FUENTE / "medios.json")))
        cls.fichas = {slug: leer(P.FUENTE / "fichas" / f"{slug}.md") for slug in P.ORDEN}

    def test_fechas_de_articulo_y_sitemap(self):
        entradas = ET.parse(RAIZ / "sitemap.xml").getroot()
        fechas = {url.findtext("{*}loc"): url.findtext("{*}lastmod") for url in entradas}
        for slug in P.ORDEN:
            with self.subTest(slug=slug):
                ruta = f"pollos/{slug}.html"
                bloques = re.findall(r'<script type="application/ld\+json">(.*?)</script>',
                                     leer(RAIZ / ruta), re.S)
                articulo, = (obj for obj in map(json.loads, bloques) if obj["@type"] == "Article")
                publicada = date.fromisoformat(articulo["datePublished"])
                modificada = date.fromisoformat(articulo["dateModified"])
                self.assertLessEqual(publicada, modificada)
                self.assertEqual(modificada.isoformat(), fechas[f"{P.SITIO}/{ruta}"])
                self.assertEqual(modificada.isoformat(), self.medios[slug]["dateModified"])

    def test_pie_compartido_no_se_reescribe(self):
        original = leer(RAIZ / "razas.html")
        self.assertEqual(P.enlazar_razas(original), original)

    def test_indice_conserva_su_propio_buscador_y_menu(self):
        original = leer(RAIZ / "pollos-engorde.html")
        sin_activo = original.replace('data-nav="pollos" aria-current="page"', 'data-nav="pollos"')
        nuevo = P.indice(sin_activo, self.fichas, self.medios, self.razas)
        self.assertEqual(nuevo, original)
        self.assertNotIn('id="filtrar-ficha"', nuevo)
        self.assertIn('data-nav="pollos" aria-current="page"', nuevo)

    def test_fichas_marcan_pollos_y_no_reviven_notas_internas(self):
        piezas = self.razas.piezas_plantilla("pollos")
        for slug in P.ORDEN:
            with self.subTest(slug=slug):
                html = P.pagina(slug, self.fichas[slug], self.medios[slug], piezas, self.razas)
                self.assertIn('data-nav="pollos" aria-current="page"', self.razas.bloque_menu(html))
                self.assertNotIn("Sin dato fiable", html)
                self.assertNotIn("Sin datos de conversión", html)

    def test_sitemap_anade_solo_la_url_que_falta(self):
        original = leer(RAIZ / "sitemap.xml")
        datos = json.loads(leer(P.FUENTE / "medios.json"))
        rutas = {"pollos-engorde.html": datos["indice"]["dateModified"]}
        rutas.update({f"pollos/{slug}.html": self.medios[slug]["dateModified"] for slug in P.ORDEN})
        with tempfile.TemporaryDirectory() as ruta, patch.object(P, "RAIZ", Path(ruta)):
            sitemap = P.RAIZ / "sitemap.xml"
            for rel, fecha in rutas.items():
                with self.subTest(ruta=rel):
                    url = f"<url><loc>{P.SITIO}/{rel}</loc><lastmod>{fecha}</lastmod></url>"
                    self.assertEqual(original.count(url), 1)
                    if rel.startswith("pollos/"):
                        self.assertIn(f'"dateModified": "{fecha}"', leer(RAIZ / rel))
                    sin_url = original.replace(url + "\n", "")
                    self.assertNotEqual(sin_url, original)
                    sitemap.write_text(sin_url, encoding="utf-8")
                    P.actualizar_sitemap()
                    nuevo = leer(sitemap)
                    self.assertEqual(nuevo.count(url), 1)
                    self.assertEqual(nuevo.replace(url + "\n", ""), sin_url)
                    P.actualizar_sitemap()
                    self.assertEqual(leer(sitemap), nuevo)


if __name__ == "__main__":
    unittest.main()
