import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sin_tienda import clase_destino, documento, limpiar, retirada
from generar import actualizar_sitemap


class TestRetiradaTienda(unittest.TestCase):
    def test_rutas(self):
        for r in ('/tienda', '/tienda/', '/comparativas/pagina.html', '/recomendados.html'):
            self.assertTrue(retirada(r))
        for r in ('/tienda.html', '/comparativas.html', '/ebooks/', '/razas/tienda.html'):
            self.assertFalse(retirada(r))
        self.assertEqual(clase_destino('blog/guia.html', '../tienda/p/x/?q=1#p'), 'tienda interna')
        self.assertEqual(clase_destino('guias.html', 'https://www.amazon.es/dp/EJEMPLO'), 'Amazon')
        self.assertFalse(clase_destino('blog/guia.html', '../ebooks/#guia-empezar'))
        self.assertEqual(clase_destino('blog/guia.html', '../tienda.html'), 'tienda interna')

    def test_programa_propio_archivado_sin_alterar_ebooks(self):
        origen = ('<ul><li><a href="/afiliados.html#alta">Afiliados</a></li>'
                  '<li><a href="../afiliados-condiciones.html">Condiciones de afiliados</a></li></ul>'
                  '<p>Consulta <a href="/afiliados.html">la información del programa</a>.</p>'
                  '<a href="/ebooks/#guia-empezar">Guía</a><a href="/app-gallinas/">App</a>'
                  '<a href="https://ejemplo.org/afiliados.html">Fuente</a>')
        salida = limpiar('blog/guia.html', origen)
        self.assertIn('<p>Consulta la información del programa.</p>', salida)
        self.assertIn('/ebooks/#guia-empezar', salida)
        self.assertIn('/app-gallinas/', salida)
        self.assertIn('https://ejemplo.org/afiliados.html', salida)
        self.assertFalse(documento('blog/guia.html', salida).enlaces)
        self.assertEqual(limpiar('blog/guia.html', salida), salida)
        self.assertTrue(retirada('/afiliados.html'))
        self.assertTrue(retirada('/afiliados-condiciones.html'))
        xml = ('<urlset><url><loc>https://granjarentable.com/afiliados.html</loc></url>'
               '<url><loc>https://granjarentable.com/afiliados-condiciones.html</loc></url>'
               '<url><loc>https://granjarentable.com/ebooks/</loc></url></urlset>')
        self.assertNotIn('afiliados', actualizar_sitemap(xml, []))
        self.assertIn('/ebooks/', actualizar_sitemap(xml, []))

    def test_material_conserva_contexto_y_fuentes(self):
        origen = ('<section><h2>Material que te hace falta</h2><ul><li>'
                  '<a href="../tienda/p/x/"><strong>Bebedero estable</strong></a>: revisa el apoyo.'
                  '</li></ul><a href="https://example.org/datos">Fuente</a>'
                  '<a href="/ebooks/#guia-empezar">Guía</a></section>')
        salida = limpiar('blog/guia.html', origen)
        self.assertIn('<strong>Bebedero estable</strong>: revisa el apoyo.', salida)
        self.assertIn('href="https://example.org/datos"', salida)
        self.assertIn('href="/ebooks/#guia-empezar"', salida)
        self.assertFalse(documento('blog/guia.html', salida).enlaces)
        self.assertEqual(limpiar('blog/guia.html', salida), salida)

    def test_portada_quita_comercio_y_no_las_apps(self):
        origen = ('<div class="gr-slide gr-shop-slide"><div><a href="tienda/">Tienda</a></div></div>'
                  '<aside class="gr-amazon-banner"><div><a href="tienda/">Tienda</a></div></aside>'
                  '<div class="gr-ventas-carril gr-ventas-carril-ebooks"><a href="/ebooks/">Ebooks</a></div>'
                  '<div class="gr-slide"><a href="/app-gallinas/">Gallinas</a></div>')
        salida = limpiar('index.html', origen)
        self.assertNotIn('tienda/', salida)
        self.assertIn('/app-gallinas/', salida)
        self.assertIn('/ebooks/', salida)

    def test_404_y_razas(self):
        error = '<li><a href="tienda/">Tienda</a>: busca por nombre o categoría.</li><a href="guias.html">Guías</a>'
        s = limpiar('404.html', error)
        self.assertIn('href="/guias.html"', s)
        self.assertIn('href="/ebooks/"', s)
        hub = '<header><a href="/afiliados.html">Afiliados</a></header><main><p>Tienda</p><section id="comparativas-razas"><a href="/razas.html">Razas</a></section></main>'
        s = limpiar('comparativas.html', hub)
        self.assertIn('id="comparativas-razas"', s)
        self.assertNotIn('Tienda', s)
        self.assertNotIn('afiliados.html', s)
        self.assertEqual(limpiar('comparativas.html', s), s)

if __name__ == '__main__':
    unittest.main()
