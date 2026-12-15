import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "blog"))
from generar import actualizar_sitemap, quitar_enlaces_afiliacion_propia


class AfiliadosFueraSitemap(unittest.TestCase):
    def test_enlaces_de_programa_no_tienda(self):
        html = (
            '<ul><li><a href="/afiliados-condiciones.html">Condiciones</a></li>'
            "<li><a href='../afiliados.html#alta'>Alta</a></li>"
            '<li><a href="/terminos.html">Términos</a></li></ul>'
            '<a href="https://amazon.com/dp/ejemplo">Destino externo</a>'
        )
        self.assertEqual(
            quitar_enlaces_afiliacion_propia(html),
            '<ul><li><a href="/terminos.html">Términos</a></li></ul>'
            '<a href="https://amazon.com/dp/ejemplo">Destino externo</a>',
        )

    def test_sitemap_no_reincorpora_el_programa(self):
        base = "https://granjarentable.com/"
        previo = "<urlset><url><loc>" + base + "afiliados-condiciones.html</loc></url></urlset>"
        nuevo = actualizar_sitemap(previo, [(base + "afiliados.html", None), (base + "razas/", None)])
        self.assertNotIn("afiliados", nuevo)
        self.assertIn(base + "razas/", nuevo)


if __name__ == "__main__":
    unittest.main()
