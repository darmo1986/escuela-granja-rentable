import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from generar import Fallo, SITIO, actualizar_sitemap, indice_razas  # noqa: E402


class IndiceRazasTest(unittest.TestCase):
    def preparar(self, raiz):
        fuente = raiz / "_fuentes/razas"
        (fuente / "fichas").mkdir(parents=True)
        (fuente / "medios.json").write_text(
            '{"aprobada":{"nombre":"Á ou & B"},"revision":{"nombre":"Revisión"},'
            '"suelta":{"nombre":"Suelta"},"oculta":{"nombre":"Oculta"}}', encoding="utf-8"
        )
        htmls = {}
        for slug, estado in (("aprobada", ""), ("revision", "borrador: true\n"),
                             ("suelta", "borrador: false\n"), ("oculta", "")):
            (fuente / "fichas" / f"{slug}.md").write_text(
                f"---\nslug: {slug}\n{estado}---\n# ficha\n", encoding="utf-8"
            )
            url = SITIO + f"/razas/{slug}.html"
            htmls[f"razas/{slug}.html"] = '<link rel="canonical" href="' + url + '">'
        htmls["razas/oculta.html"] += '<meta name="robots" content="noindex,follow">'
        sitemap = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
            f"<url><loc>{SITIO}/razas/{slug}.html</loc></url>"
            for slug in ("aprobada", "revision", "huevos-por-color", "mejores-razas-huevos", "oculta")
        ) + "</urlset>"
        return htmls, sitemap

    def test_solo_el_manifiesto_publicado_sin_borradores_ni_noindex(self):
        with tempfile.TemporaryDirectory() as temp:
            raiz = Path(temp)
            htmls, sitemap = self.preparar(raiz)
            salida = indice_razas(raiz, htmls, sitemap)
            self.assertIn('href="aprobada.html">Á ou &amp; B', salida)
            self.assertNotIn('href="revision.html"', salida)
            self.assertNotIn('href="suelta.html"', salida)
            self.assertNotIn('href="oculta.html"', salida)
            self.assertEqual(salida.count('<li class="raza">'), 1)

    def test_destino_de_ficha_ausente_es_error(self):
        with tempfile.TemporaryDirectory() as temp:
            raiz = Path(temp)
            htmls, sitemap = self.preparar(raiz)
            del htmls["razas/aprobada.html"]
            with self.assertRaisesRegex(Fallo, "razas/aprobada.html"):
                indice_razas(raiz, htmls, sitemap)

    def test_sitemap_no_duplica_indice_al_regenerar(self):
        raiz_url = SITIO + "/razas/"
        primero = actualizar_sitemap("<urlset></urlset>", [(raiz_url, None)])
        segundo = actualizar_sitemap(primero, [(raiz_url, None)])
        self.assertEqual(segundo.count(f"<loc>{raiz_url}</loc>"), 1)


if __name__ == "__main__":
    unittest.main()
