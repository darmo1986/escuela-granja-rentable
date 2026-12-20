import base64
import importlib.util
import tempfile
import unittest
from pathlib import Path

RAIZ_REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('verificador', Path(__file__).resolve().parents[1] / 'verificar_publicacion.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
spec_decodificador = importlib.util.spec_from_file_location('decodificador', RAIZ_REPO / 'blog' / 'decodificar_iconos.py')
decodificador = importlib.util.module_from_spec(spec_decodificador)
spec_decodificador.loader.exec_module(decodificador)


class Publicacion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.activos = ''.join(f'<script src="js/{x}.js?v=prueba"></script>' for x in ['config','app','site'])
        self.home = '<link rel="manifest" href="manifest.webmanifest"><a href="curso.html" data-inicio-curso>Empezar el curso gratis</a><section aria-labelledby="recientes-titulo"><article class="gr-article">Nuevo</article></section>' + self.activos
        (self.raiz / 'index.html').write_text(self.home)
        (self.raiz / 'blog').mkdir()
        (self.raiz / 'blog/tema.html').write_text(self.activos)
        (self.raiz / 'blog/gallos.html').write_text('Categoría')
        self.posts = [{'slug':'tema','publicar':True}]
        (self.raiz / 'ebooks').mkdir()
        for rel in ('tienda.html', 'comparativas.html', 'ebooks/index.html', 'guias.html', '404.html'):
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
        for rel in ('img/favicon.png', 'img/app/icono.webp',
                    'img/app/destacada.jpg', 'img/app/destacada.webp'):
            ruta = self.raiz / rel
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_bytes((RAIZ_REPO / rel).read_bytes())
        ico_a85 = (RAIZ_REPO / 'favicon.ico.a85').read_bytes()
        (self.raiz / 'favicon.ico').write_bytes(
            base64.a85decode(b''.join(ico_a85.split()), adobe=True))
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

    def test_rechaza_hash_incorrecto_en_activos_de_marca(self):
        for rel in v.SHA256_ASSETS_MARCA_PUBLICADOS:
            with self.subTest(asset=rel):
                (self.raiz / rel).write_bytes(b'emblema antiguo')
                errores = self.errores()
                self.assertTrue(any(
                    f'Contenido de marca inesperado en {rel}' in error
                    for error in errores
                ))

    def test_rechaza_favicon_publicado_ausente(self):
        (self.raiz / 'favicon.ico').unlink()
        self.assertTrue(any(
            'Falta un archivo de marca publicado: favicon.ico' in error
            for error in self.errores()
        ))

    def test_decodificador_falla_si_falta_fuente_obligatoria(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                decodificador.restaurar_iconos(Path(tmp))

    def test_decodificador_rechaza_bytes_no_aprobados(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / 'favicon.ico.a85').write_bytes(
                base64.a85encode(b'emblema antiguo', adobe=True))
            (raiz / 'img').mkdir()
            (raiz / 'img/favicon.png.a85').write_bytes(
                (RAIZ_REPO / 'img/favicon.png.a85').read_bytes())
            with self.assertRaisesRegex(ValueError, 'SHA-256 no aprobado'):
                decodificador.restaurar_iconos(raiz)
            self.assertFalse((raiz / 'favicon.ico').exists())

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
