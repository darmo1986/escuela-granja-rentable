"""Comprobaciones del índice público del buscador del blog."""
from datetime import date
import importlib.util
import json
import re
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("generar_buscar", Path(__file__).resolve().parents[1] / "generar.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def entrada(slug="pollitos", **extra):
    datos = dict(slug=slug, titulo="Alimentación de pollitos", descripcion="Compara etiquetas", categoria="alimentacion", publicar=True, noindex=False)
    datos.update(extra)
    return datos


class Buscador(unittest.TestCase):
    def indice(self, html):
        bloque = re.search(r'<script type="application/json" data-blog-indice>(.*?)</script>', html, re.S)
        return json.loads(bloque.group(1))

    def test_excluye_borradores_y_noindex(self):
        html = g.buscador_blog([entrada(), entrada("borrador", publicar=False), entrada("retirado", noindex=True)])
        self.assertEqual([p["href"] for p in self.indice(html)], ["/blog/pollitos.html"])

    def test_incluye_categorias_y_descripciones(self):
        html = g.buscador_blog([entrada(), entrada("incubar", categoria="incubacion")])
        self.assertEqual([p["categoria"] for p in self.indice(html)], ["Alimentación", "Incubación"])
        self.assertEqual(self.indice(html)[0]["descripcion"], "Compara etiquetas")

    def test_negocios_aparece_en_busqueda_y_navegacion(self):
        html = g.buscador_blog([entrada('venta-pollitos', categoria='negocios')])
        self.assertEqual(self.indice(html)[0]['categoria'], 'Negocios con gallinas')
        self.assertIn('negocios-con-gallinas.html', g.categorias_nav('negocios'))

    def test_codornices_aparece_en_busqueda_y_navegacion(self):
        html = g.buscador_blog([entrada('codornices-agua', categoria='codornices')])
        self.assertEqual(self.indice(html)[0]['categoria'], 'Cuidados de codornices')
        self.assertIn('cuidados-codornices.html', g.categorias_nav('codornices'))

    def test_noticias_publicadas_sin_borradores_ni_rutas_duplicadas(self):
        noticia = dict(publicar=True, slug="ayudas-salmonela-andalucia", fecha=date(2026, 12, 19),
                       titulo_seo="Ayudas avícolas en Andalucía", descripcion="Información sobre la convocatoria.")
        ruta = g.url_noticia(noticia["slug"])
        borrador = dict(noticia, publicar=False, slug="borrador")
        html = g.buscador_blog([entrada()], [{"href": ruta}], [noticia, borrador])
        filas = self.indice(html)
        self.assertEqual([f["href"] for f in filas], ["/blog/pollitos.html", ruta])
        self.assertEqual(filas[1]["categoria"], "Noticias")
        self.assertIn(g.fecha_larga(noticia["fecha"]), filas[1]["descripcion"])

    def test_curso_solo_si_es_publico_y_canonico(self):
        pagina = f'<link rel="canonical" href="{g.SITIO}/curso.html"><h1>Curso de avicultura</h1>'
        def buscar(texto):
            return g.recursos_busqueda(Path(__file__).parent, {"curso.html": texto})
        self.assertEqual([f["href"] for f in buscar(pagina)], ["/curso.html"])
        self.assertEqual(buscar(pagina + '<meta name="robots" content="noindex">'), [])
        self.assertEqual(buscar(pagina.replace("/curso.html", "/")), [])

    def test_archivos_con_titulos_y_descripciones_propios(self):
        self.assertEqual(set(g.ARCHIVOS_BLOG), set(g.CATS))
        for campo in (0, 1):
            self.assertEqual(len({f[campo] for f in g.ARCHIVOS_BLOG.values()}), len(g.CATS))
        for titulo, descripcion, destino, texto in g.ARCHIVOS_BLOG.values():
            self.assertLessEqual(len(g.titulo_visible(titulo)), g.MAX_TITULO)
            self.assertLessEqual(len(descripcion), g.MAX_DESCRIPCION)
            self.assertTrue(destino.startswith("/") and texto)

    def test_texto_no_cierra_el_script(self):
        titulo = "</script><b>Texto</b>"
        html = g.buscador_blog([entrada(titulo=titulo)])
        self.assertEqual(self.indice(html)[0]["titulo"], titulo)
        self.assertNotIn("</script><b>", html)
        self.assertIn("data-blog-buscar hidden", html)

    def test_sin_publicos_no_hay_controles(self):
        self.assertEqual(g.buscador_blog([]), "")
        self.assertEqual(g.buscador_blog([entrada(publicar=False)]), "")


if __name__ == "__main__":
    unittest.main()
