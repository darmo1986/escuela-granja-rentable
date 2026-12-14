"""Pruebas del cierre temporal del programa propio; no alteran Amazon."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ocultar_afiliados import ocultar, sin_enlaces, verificar_ocultos


class AfiliadosCerrados(unittest.TestCase):
    def test_solo_se_quitan_destinos_propios(self):
        tienda = '<a href="https://www.amazon.com/dp/B089XZVZMP">Amazon</a>'
        html = ('<li><a href="/afiliados-condiciones.html">Condiciones</a></li>'
                '<a class="head-link" href="../afiliados.html#alta"><svg></svg>Afiliados</a>'
                '<a href="https://granjarentable.com/afiliados.html">Enlace absoluto</a>'
                + tienda)
        self.assertEqual(sin_enlaces(html), tienda)

    def test_compilacion_falla_si_reaparece_la_ruta_o_el_sitemap(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "index.html").write_text('<a href="/afiliados.html">Alta</a>', encoding="utf-8")
            (p / "sitemap.xml").write_text('<urlset><url><loc>https://granjarentable.com/afiliados-condiciones.html</loc></url></urlset>', encoding="utf-8")
            (p / "afiliados-condiciones.html").touch()
            self.assertEqual(len(verificar_ocultos(p)), 3)
            self.assertEqual(ocultar(p), 1)
            self.assertEqual(ocultar(p), 0)
            self.assertEqual(len(verificar_ocultos(p)), 2)
