#!/usr/bin/env python3
"""Regresiones del verificador, sin tráfico ni dependencias externas."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest

import sitemap

TIENDA = sitemap.ORIGEN + "/tienda/"
ENFERMEDAD = sitemap.ORIGEN + "/enfermedades/coriza.html"


def documento(*urls):
    return '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
        f"<url><loc>{u}</loc></url>" for u in urls
    ) + "</urlset>\n"


class PruebasSitemap(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        raiz = Path(temp.name)
        self.base = raiz / "base"
        self.candidata = raiz / "candidata"
        self.salida = self.candidata / "_site"
        self.base.mkdir()
        self.salida.mkdir(parents=True)
        self.primera = raiz / "primera.xml"
        self.escribir(self.base / "sitemap.xml", documento(TIENDA))

    @staticmethod
    def escribir(ruta, texto):
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto, encoding="utf-8")

    def construir(self, *urls):
        texto = documento(*urls)
        for ruta in (self.primera, self.candidata / "sitemap.xml", self.salida / "sitemap.xml"):
            self.escribir(ruta, texto)

    def analizar(self):
        with redirect_stdout(io.StringIO()):
            return sitemap.comprobar(self.base, self.candidata, self.primera)

    def test_legado_puede_omitir_normativa(self):
        self.construir(TIENDA)
        self.assertEqual(self.analizar(), [])

    def test_integrada_exige_una_normativa(self):
        self.escribir(self.candidata / sitemap.MARCADOR, "")
        self.construir(TIENDA)
        self.assertTrue(any("exactamente una vez" in x for x in self.analizar()))
        self.construir(TIENDA, sitemap.NORMATIVA)
        ruta = self.salida / "normativa-avicola/index.html"
        self.escribir(ruta, f'<link rel="canonical" href="{sitemap.NORMATIVA}">')
        self.assertEqual(self.analizar(), [])
        self.escribir(ruta, f'<link rel="canonical" href="{sitemap.NORMATIVA}"><meta name="robots" content="noindex">')
        self.assertTrue(any("noindex" in x for x in self.analizar()))

    def test_no_pierde_normativa_ya_incluida_en_base(self):
        self.escribir(self.base / "sitemap.xml", documento(TIENDA, sitemap.NORMATIVA))
        self.construir(TIENDA)
        self.assertTrue(any("Baja no autorizada" in x for x in self.analizar()))

    def test_detecta_duplicados_y_tienda_perdida(self):
        self.construir(TIENDA, TIENDA)
        with self.assertRaisesRegex(ValueError, "duplicadas"):
            self.analizar()
        self.construir(ENFERMEDAD)
        self.assertTrue(any(x.endswith(TIENDA) for x in self.analizar()))

    def test_retiro_clinico_requiere_excepcion_exacta_y_noindex(self):
        self.escribir(self.base / "sitemap.xml", documento(TIENDA, ENFERMEDAD))
        self.construir(TIENDA)
        self.assertTrue(any(x.endswith(ENFERMEDAD) for x in self.analizar()))
        excepcion = f"{ENFERMEDAD}\tRetenida para revisión veterinaria.\n"
        self.escribir(self.candidata / sitemap.RETIROS, excepcion)
        html = self.salida / "enfermedades/coriza.html"
        self.assertTrue(any("sin HTML de revisión" in x for x in self.analizar()))
        self.escribir(html, '<meta name="robots" content="index,follow">')
        self.assertTrue(any("indexable" in x for x in self.analizar()))
        self.escribir(html, '<meta name="robots" content="noindex,follow">')
        self.assertEqual(self.analizar(), [])
        self.escribir(self.base / sitemap.RETIROS, excepcion)
        self.assertTrue(any("Baja no autorizada" in x for x in self.analizar()))

    def test_retiro_sin_efecto_y_prohibicion_de_patrones(self):
        self.construir(TIENDA)
        self.escribir(self.candidata / sitemap.RETIROS, f"{ENFERMEDAD}\tNo debe quedar sin efecto.\n")
        self.assertTrue(any("sin pérdida correspondiente" in x for x in self.analizar()))
        self.escribir(self.candidata / sitemap.RETIROS, sitemap.ORIGEN + "/enfermedades/*\tNo se admiten patrones.\n")
        with self.assertRaisesRegex(ValueError, "inválido"):
            self.analizar()

    def test_otras_fichas_no_admiten_excepcion(self):
        self.construir(TIENDA)
        self.escribir(self.candidata / sitemap.RETIROS,
                      sitemap.ORIGEN + "/enfermedades/otra.html\tNo se autorizó esta baja.\n")
        with self.assertRaisesRegex(ValueError, "inválido"):
            self.analizar()

    def test_idempotencia_y_salida_real_por_separado(self):
        self.construir(TIENDA)
        self.escribir(self.primera, documento(ENFERMEDAD))
        self.escribir(self.salida / "sitemap.xml", documento(TIENDA, ENFERMEDAD))
        errores = self.analizar()
        self.assertEqual(sum("regeneraciones" in x or "artefacto" in x for x in errores), 2)


if __name__ == "__main__":
    unittest.main()
