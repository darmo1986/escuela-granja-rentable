import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verificar_publicacion as v


class Publicacion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.activos = ''.join(f'<script src="js/{x}.js?v=prueba"></script>' for x in ['config','app','site'])
        self.home = '<link rel="canonical" href="/"><link rel="manifest" href="manifest.webmanifest"><a href="curso.html" data-inicio-curso>Empezar el curso gratis</a><section aria-labelledby="recientes-titulo"><article class="gr-article">Nuevo</article></section>' + self.activos
        (self.raiz / 'index.html').write_text(self.home)
        (self.raiz / 'blog').mkdir()
        (self.raiz / 'blog/tema.html').write_text(self.activos)
        (self.raiz / 'blog/gallos.html').write_text('Categoría')
        self.posts = [{'slug':'tema','publicar':True}]
        (self.raiz / 'ebooks').mkdir()
        for rel in ('tienda.html', 'comparativas.html', 'ebooks/index.html', 'guias.html', '404.html', 'curso.html'):
            (self.raiz / rel).write_text('Conservar')
        (self.raiz / 'sitemap.xml').write_text('<urlset><url><loc>https://granjarentable.com/</loc></url></urlset>')
        for rel in ('manifest.webmanifest', 'sw.js', 'js/pwa.js',
                    'img/icon-192.png', 'img/icon-512.png',
                    'img/icon-maskable-512.png', 'img/apple-touch-icon.png',
                    'app-gallinas/manifest.webmanifest',
                    'app-codornices/huevos/manifest.webmanifest',
                    'app-codornices/carne/manifest.webmanifest'):
            ruta = self.raiz / rel
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_text('PWA')
        for rel in ('app.html', 'app-gallinas/index.html',
                    'app-codornices/huevos/index.html', 'app-codornices/carne/index.html',
                    'calculadora.html', 'hoja-registro-puesta.html'):
            ruta = self.raiz / rel
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_text('<link rel="manifest" href="manifest.webmanifest">')

    def tearDown(self):
        self.tmp.cleanup()

    def errores(self):
        return v.verificar_salida(self.raiz, 'prueba', self.posts, ['gallos'])

    def test_salida_valida(self):
        self.assertEqual(self.errores(), [])

    def test_sitemap_con_indice_de_directorio_y_pagina_ausente(self):
        mapa = self.raiz / 'sitemap.xml'
        mapa.write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                        '<url><loc>https://granjarentable.com/blog/</loc></url></urlset>')
        self.assertEqual(self.errores(), ['Falta el HTML del sitemap: https://granjarentable.com/blog/'])
        (self.raiz / 'blog/index.html').write_text('<link rel="canonical" href="/blog/">')
        self.assertEqual(self.errores(), [])

    def test_sitemap_no_exige_incluir_otras_paginas(self):
        (self.raiz / '404.html').write_text('<meta name="robots" content="noindex">')
        (self.raiz / 'guias.html').write_text('<meta name="robots" content="index,follow">')
        self.assertEqual(self.errores(), [])

    def test_sitemap_exige_una_canonica_con_destino(self):
        url = 'https://granjarentable.com/'
        propia = '<link rel="canonical" href="/">'
        for marcado, error in (
            ('', 'Falta la canónica en sitemap'),
            ('<link rel="canonical">', 'Canónica vacía en sitemap'),
            ('<link rel="canonical" href="">', 'Canónica vacía en sitemap'),
            ('<link rel="canonical" href="   ">', 'Canónica vacía en sitemap'),
            (propia * 2, 'Varias canónicas en sitemap'),
            (propia + '<link rel="canonical" href="/blog/">', 'Varias canónicas en sitemap'),
        ):
            with self.subTest(marcado=marcado):
                (self.raiz / 'index.html').write_text(self.home.replace(propia, marcado))
                self.assertEqual(self.errores(), [f'{error}: {url}'])

    def test_sitemap_comprueba_base_y_salto_inmediato(self):
        url = 'https://granjarentable.com/'
        for marcado, error in (
            ('<base href="https://otro.example/">', 'Canónica distinta en sitemap'),
            ('<meta http-equiv="refresh" content="0; URL=/curso.html">', 'Redirección en sitemap'),
        ):
            with self.subTest(marcado=marcado):
                (self.raiz / 'index.html').write_text(marcado + self.home)
                self.assertEqual(self.errores(), [f'{error}: {url}'])
        (self.raiz / 'index.html').write_text('<meta http-equiv="refresh" content="60">' + self.home)
        self.assertEqual(self.errores(), [])

    def test_sitemap_con_senales_contradictorias(self):
        url = 'https://granjarentable.com/blog/tema.html'
        (self.raiz / 'sitemap.xml').write_text(f'<urlset><url><loc>{url}</loc></url></urlset>')
        propia = f'<link rel="canonical" href="{url}">'
        for marcado, error in (
            (propia + '<meta name="robots" content="noindex,follow">', 'Página noindex en sitemap'),
            (propia + '<meta name="ROBOTS" content="index"><meta name="Googlebot" content="NONE">',
             'Página noindex en sitemap'),
            ('<link rel="canonical" href="/blog/">', 'Canónica distinta en sitemap'),
        ):
            with self.subTest(marcado=marcado):
                (self.raiz / 'blog/tema.html').write_text(marcado + self.activos)
                self.assertEqual(self.errores(), [f'{error}: {url}'])

    def test_detecta_exclusion_por_prefijo_de_alias_y_razas(self):
        for ruta in ('tienda.html', 'comparativas.html'):
            (self.raiz / ruta).unlink()
        self.assertEqual(self.errores(), [
            'Falta una ruta que debe conservarse: tienda.html',
            'Falta una ruta que debe conservarse: comparativas.html',
        ])

    def test_rechaza_portada_sin_generar(self):
        (self.raiz / 'index.html').write_text('<a href="razas.html" data-slide class="is-active">Razas</a><script src="js/site.js"></script>')
        errores = self.errores()
        self.assertTrue(any('novedades' in e for e in errores))
        self.assertTrue(any('versión común' in e for e in errores))

    def test_rechaza_articulo_o_categoria_ausente(self):
        (self.raiz / 'blog/tema.html').unlink()
        (self.raiz / 'blog/gallos.html').unlink()
        self.assertEqual(len(self.errores()), 2)

    def test_rechaza_fuentes_internas_publicadas(self):
        (self.raiz / '_fuentes').mkdir()
        self.assertTrue(any('fuente interna' in e for e in self.errores()))

    def test_enlaces_locales_desde_una_subcarpeta(self):
        pagina = self.raiz / 'blog/tema.html'
        enlaces = ('<a href="../ebooks/?origen=blog#guia">PDF</a>'
                   '<a href="https://otro.example/externo.html">Fuente</a>'
                   '<a href="#contenido">Saltar</a>')
        pagina.write_text(self.activos + enlaces)
        self.assertEqual(self.errores(), [])
        pagina.write_text(self.activos + enlaces + '<a href="../ausente.html#tema">Guía</a>')
        self.assertEqual(self.errores(), ['blog/tema.html: destino interno ausente: ../ausente.html#tema'])

    def test_redirecciones_internas(self):
        def salto(origen, destino):
            (self.raiz / origen).write_text(f'<meta content="0; URL={destino}" http-equiv="refresh">')

        salto('antes.html', 'https://granjarentable.com/curso.html')
        self.assertEqual(self.errores(), [])
        salto('curso.html', '/guias.html')
        self.assertEqual(self.errores(), ['antes.html: redirección encadenada a curso.html'])
        salto('curso.html', '/antes.html')
        self.assertCountEqual(self.errores(), [
            'antes.html: redirección encadenada a curso.html',
            'curso.html: redirección encadenada a antes.html',
        ])
        salto('curso.html', '/ausente.html')
        self.assertIn('curso.html: destino interno ausente: /ausente.html', self.errores())
        salto('antes.html', '/antes.html#inicio')
        salto('curso.html', 'https://otro.example/')
        self.assertEqual(self.errores(), ['antes.html: redirección a sí misma'])

    def test_rechaza_tienda_y_enlaces_heredados_incluida_404(self):
        tienda = self.raiz / 'tienda'
        tienda.mkdir()
        pagina = self.raiz / '404.html'
        pagina.write_text('<a href="/tienda/">Tienda</a><a href="https://www.amazon.com/dp/EJEMPLO">Ficha</a>')
        self.assertTrue(any('Escaparate aún incluido' in e for e in self.errores()))
        self.assertTrue(any('404.html: destino retirado (tienda interna)' in e for e in self.errores()))
        self.assertTrue(any('404.html: destino retirado (Amazon)' in e for e in self.errores()))
        tienda.rmdir()
        pagina.write_text('<a href="/ebooks/">Guías en PDF</a>')
        self.assertEqual(self.errores(), [])

    def test_rechaza_accion_principal_ajena_al_curso(self):
        (self.raiz / 'index.html').write_text(self.home.replace('href="curso.html"', 'href="razas.html"'))
        self.assertTrue(any('acción principal' in e for e in self.errores()))

    def test_rechaza_promocion_antes_del_curso(self):
        (self.raiz / 'index.html').write_text('<section data-promo-carousel></section>' + self.home)
        self.assertTrue(any('acción principal' in e for e in self.errores()))

    def test_rechaza_inicio_rotativo(self):
        (self.raiz / 'index.html').write_text('<section data-hero>' + self.home + '</section>')
        self.assertTrue(any('acción principal' in e for e in self.errores()))


if __name__ == '__main__':
    unittest.main()
