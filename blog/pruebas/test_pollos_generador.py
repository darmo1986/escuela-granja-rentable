"""Regresiones del catálogo de pollos y del menú compartido."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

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

    def test_fechas_de_fichas_y_sitemap(self):
        piezas = self.razas.piezas_plantilla("pollos")
        sitemap = leer(RAIZ / "sitemap.xml")
        for slug in P.ORDEN:
            with self.subTest(slug=slug):
                ruta = f"pollos/{slug}.html"
                fecha = self.medios[slug].get("dateModified", P.FECHA_INICIAL)
                self.assertIn(f"<loc>{P.SITIO}/{ruta}</loc><lastmod>{fecha}</lastmod>", sitemap)
                generado = P.pagina(slug, self.fichas[slug], self.medios[slug], piezas, self.razas)
                for html in (leer(RAIZ / ruta), generado):
                    self.assertIn(f'"datePublished": "{P.FECHA_INICIAL}"', html)
                    self.assertIn(f'"dateModified": "{fecha}"', html)

    def test_sitemap_anade_solo_la_url_que_falta(self):
        original = leer(RAIZ / "sitemap.xml")
        with tempfile.TemporaryDirectory() as ruta, patch.object(P, "RAIZ", Path(ruta)):
            sitemap = P.RAIZ / "sitemap.xml"
            fecha = self.medios["kuroiler"]["dateModified"]
            url = f"<url><loc>{P.SITIO}/pollos/kuroiler.html</loc><lastmod>{fecha}</lastmod></url>"
            self.assertIn(url, original)
            sin_url = original.replace(url + "\n", "")
            sitemap.write_text(sin_url, encoding="utf-8")
            P.actualizar_sitemap(self.medios)
            nuevo = leer(sitemap)
            self.assertEqual(nuevo.count(url), 1)
            self.assertEqual(nuevo.replace(url + "\n", ""), sin_url)
            P.actualizar_sitemap(self.medios)
            self.assertEqual(leer(sitemap), nuevo)


if __name__ == "__main__":
    unittest.main()
