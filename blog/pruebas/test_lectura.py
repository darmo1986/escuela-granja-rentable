"""Navegación y novedades que se generan junto al contenido público."""
import importlib.util
import re
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("generar_lectura", Path(__file__).resolve().parents[1] / "generar.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


class Lectura(unittest.TestCase):
    def test_anclas_repetidas_tildes_y_entidades(self):
        cuerpo, indice = g.indice_articulo('<h2>Agua y ventilación</h2><p>Texto</p><h3>Qué &amp; cómo</h3><h2>Agua y ventilación</h2>')
        ids = re.findall(r'id="([^"]+)"', cuerpo)
        self.assertEqual(ids, ['apartado-agua-y-ventilacion', 'apartado-que-como', 'apartado-agua-y-ventilacion-2'])
        self.assertEqual(len(set(ids)), 3)
        for ancla in ids:
            self.assertIn(f'href="#{ancla}"', indice)
        self.assertIn('Qué &amp; cómo', indice)
        self.assertNotIn('&amp;amp;', indice)
        self.assertIn('post-indice-nivel-3', indice)

    def test_indice_respeta_la_puntuacion_sin_cambiar_los_ids(self):
        cuerpo, indice = g.indice_articulo(
            '<h2>¿Qué es (<em>ejemplo</em>)?</h2>'
            '<h3><a href="/guia.html">A &amp; B</a>: datos</h3>'
            '<h3>Pre<strong>para</strong> el lote</h3>')
        self.assertIn('href="#apartado-que-es-ejemplo">¿Qué es (ejemplo)?</a>', indice)
        self.assertIn('href="#apartado-a-b-datos">A &amp; B: datos</a>', indice)
        self.assertIn('href="#apartado-pre-para-el-lote">Prepara el lote</a>', indice)
        self.assertIn('id="apartado-pre-para-el-lote"', cuerpo)
        self.assertIn('<a href="/guia.html">A &amp; B</a>', cuerpo)

    def test_el_filtro_de_promociones_respeta_los_saltos_del_indice(self):
        _, indice = g.indice_articulo('<h2>Registro del lote</h2><h3>Tienda</h3>')
        enlaces = ('<a href="/registro.html">Registro</a>'
                   '<a href="/tienda/#apartado-tienda">Tienda</a>'
                   '<a href="/ebooks/#apartado-guia">Ebooks</a>')
        self.assertEqual(g.quitar_promociones_articulo(indice + enlaces), indice)

    def test_no_colisiona_con_anclas_existentes(self):
        cuerpo, _ = g.indice_articulo('<p id="apartado-agua">X</p><h2>Agua</h2><h2>Pienso</h2>')
        self.assertIn('id="apartado-agua-2"', cuerpo)

    def test_no_agrega_indice_a_texto_sin_apartados(self):
        self.assertEqual(g.indice_articulo('<p>Texto</p>'), ('<p>Texto</p>', ''))
        self.assertEqual(g.indice_articulo('<h2>Único apartado</h2>')[1], '')

    def test_enlaces_de_categoria_distinguen_destinos_con_la_misma_foto(self):
        aves = self.entrada("aves", titulo='Aves "de patio" & agua', leccion="", imagen_800="img/blog/aves-800.webp")
        casa = self.entrada("casa", titulo="Gallinero", leccion="")
        pagina = g.secciones_nivel([aves, casa])
        for slug, titulo in [("aves", "Aves &quot;de patio&quot; &amp; agua"), ("casa", "Gallinero")]:
            self.assertIn(f'href="/blog/{slug}.html" aria-label="{titulo}"><img', pagina)
            self.assertIn(f'href="/blog/{slug}.html">Leer artículo<span class="sr"> «{titulo}»</span>', pagina)
        self.assertEqual(pagina.count(f'sizes="{g.SIZES_CATEGORIA}"'), 1)
        self.assertEqual(pagina.count('alt="Gallo doméstico de perfil"'), 2)
        for bloque in (g.tarjeta(aves, "../"), g.listado([aves], 1, [(0, 1)])):
            self.assertIn('href="/blog/aves.html">Leer artículo →</a>', bloque)

    def test_tiempo_estimado_usa_texto_y_minimo(self):
        self.assertEqual(g.minutos_lectura(''), 1)
        self.assertEqual(g.minutos_lectura('<p>' + 'palabra ' * 201 + '</p>'), 2)

    def entrada(self, slug, **extra):
        p = dict(slug=slug, titulo='Título ' + slug, descripcion='Una descripción', categoria='gallos',
                 publicar=True, noindex=False, html='<h2>Agua</h2><p>Texto</p>', imagen='img/blog/foto.webp',
                 imagen_alt='Gallo doméstico de perfil', imagen_800='')
        p.update(extra)
        return p

    def test_solo_las_tarjetas_de_categoria_usan_el_ancho_de_la_rejilla(self):
        post = self.entrada("foto", leccion="", imagen_800="img/blog/foto-800.webp")
        categoria = g.secciones_nivel([post])
        self.assertIn('srcset="../img/blog/foto-800.webp 800w, ../img/blog/foto.webp 1200w"', categoria)
        self.assertIn('sizes="auto, (min-width: 980px) 364px, (min-width: 640px) 50vw, 100vw"', categoria)
        self.assertIn('loading="lazy"', categoria)
        self.assertNotIn('srcset=', g.secciones_nivel([self.entrada("sin-variante", leccion="")]))
        for html in (g.listado([post], 1, [(0, 1)]), g.attrs_srcset("../", post)):
            self.assertIn('sizes="(max-width: 720px) 100vw, 672px"', html)

    def test_portada_excluye_borradores_noindex_y_limita_tarjetas(self):
        pagina = '<main><!-- inicio-articulos:inicio -->Viejo<!-- inicio-articulos:fin --></main>'
        posts = [self.entrada('borrador', publicar=False), self.entrada('retirado', noindex=True)]
        posts += [self.entrada(str(n)) for n in range(5)]
        salida = g.actualizar_portada(pagina, posts)
        self.assertNotIn('Viejo', salida)
        self.assertEqual(salida.count('class="gr-article"'), 3)
        self.assertNotIn('blog/borrador.html', salida)
        self.assertNotIn('blog/retirado.html', salida)
        self.assertIn('blog/0.html', salida)
        self.assertNotIn('blog/3.html', salida)
        self.assertEqual(g.actualizar_portada(salida, posts), salida)

    def test_portada_sin_marcadores_se_conserva(self):
        self.assertEqual(g.actualizar_portada('<main>Texto</main>', [self.entrada('uno')]), '<main>Texto</main>')

    def test_texto_de_portada_se_escapa(self):
        p = self.entrada('uno', titulo='<script>mal</script>')
        salida = g.actualizar_portada('<!-- inicio-articulos:inicio --><!-- inicio-articulos:fin -->', [p])
        self.assertNotIn('<script>mal', salida)
        self.assertIn('&lt;script&gt;', salida)

    def test_renueva_activos_de_los_buscadores_y_portada(self):
        for path in ['js/hero.js','css/inicio.css','js/blog-buscar.js','js/fichas-buscar.js']:
            # js/fichas-buscar.js conserva su propia versión desde el comparador de razas
            # (blog/generar.py, poner_version), igual que en razas.html y pollos-engorde.html.
            propias = {'js/hero.js': g.VERSION_PORTADA, 'css/inicio.css': g.VERSION_CSS_PORTADA,
                       'js/fichas-buscar.js': '20261128-comparar-razas'}
            version = propias.get(path, g.VERSION_ACTIVOS)
            self.assertIn(f'{path}?v={version}', g.poner_version(f'<script src="{path}?v=antiguo"></script>'))


if __name__ == '__main__':
    unittest.main()
