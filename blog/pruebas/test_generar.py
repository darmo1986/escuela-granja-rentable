#!/usr/bin/env python3
"""Pruebas del generador de Artículos. No publican nada en el sitio."""
import importlib.util
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("generar", RAIZ / "blog" / "generar.py")
generar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generar)


def webp(ruta, ancho, alto):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (ancho, alto), "#1F5E2E").save(ruta, "WEBP")


def base(tmp):
    tmp = Path(tmp)
    shutil.copytree(RAIZ / "blog" / "plantillas", tmp / "blog" / "plantillas")
    (tmp / "_articulos").mkdir(parents=True)
    (tmp / "data").mkdir()
    (tmp / "data" / "catalogo.json").write_text(json.dumps([{
        "id": "incubadora-24egg-dual",
        "nombre": "Incubadora automática 24Egg Dual",
        "alt": "Incubadora automática 24Egg Dual",
        "imagen": "img/productos/incubadora-24egg-dual.webp",
        "resumen": "Voltea los huevos sola.",
    }]), encoding="utf-8")
    (tmp / "producto").mkdir()
    (tmp / "producto" / "incubadora-24egg-dual.html").write_text("<html></html>", encoding="utf-8")
    (tmp / "lecciones").mkdir()
    (tmp / "lecciones" / "l03.html").write_text(
        "<h1><span class=\"code\">L03</span> La incubadora</h1>", encoding="utf-8")
    (tmp / "sitemap.xml").write_text(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
        "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
        "<url><loc>https://granjarentable.com/</loc></url>\n"
        "</urlset>\n", encoding="utf-8")
    (tmp / "index.html").write_text(
        "<nav id=\"site-nav\" class=\"nav\" aria-label=\"Principal\">\n"
        "<a href=\"curso.html\">Curso</a>\n</nav>\n"
        "<div class=\"shop-links\"><a class=\"btn sec\" href=\"curso.html\">Curso gratis</a></div>\n"
        "<p class=\"foot-brand\">Sitio</p>\n<ul><li><a href=\"tienda.html\">Tienda</a></li></ul>\n",
        encoding="utf-8")
    return tmp


def post(tmp, nombre, **cambios):
    datos = {
        "titulo": "Texto de prueba de incubación",
        "descripcion": "Una frase de prueba para el generador de artículos.",
        "categoria": "incubacion",
        "fecha": "2026-11-02",
        "borrador": "false",
        "leccion": "l03",
        "producto": "incubadora-24egg-dual",
        "imagen": "img/blog/prueba.webp",
        "imagen_alt": "Dibujo de un huevo al trasluz con un punto oscuro en el centro",
        "imagen_og": "img/blog/prueba-og.webp",
        "fuentes": ["Lección L03"],
    }
    cuerpo = cambios.pop("_cuerpo", "Párrafo de prueba, sin HTML.\n\n## Apartado\n\n- Una idea.")
    datos.update(cambios)
    if datos.get("imagen") and not (tmp / datos["imagen"]).is_file() and str(datos["imagen"]).startswith("img/"):
        webp(tmp / datos["imagen"], 1200, 675)
    if datos.get("imagen_og") and not (tmp / datos["imagen_og"]).is_file() and str(datos["imagen_og"]).startswith("img/"):
        webp(tmp / datos["imagen_og"], 1200, 630)
    lineas = ["---"]
    for clave, valor in datos.items():
        if clave in ("fuentes", "relacionados"):
            lineas.append(f"{clave}:")
            for item in valor:
                lineas.append(f'  - "{item}"')
        elif isinstance(valor, bool):
            lineas.append(f"{clave}: {'true' if valor else 'false'}")
        else:
            lineas.append(f"{clave}: {valor if clave in ('categoria', 'fecha', 'borrador', 'leccion', 'producto') else json.dumps(valor, ensure_ascii=False)}")
    lineas.append("---")
    lineas.append("")
    lineas.append(cuerpo)
    (tmp / "_articulos" / nombre).write_text("\n".join(lineas) + "\n", encoding="utf-8")


class Generador(unittest.TestCase):
    def test_inicio_canonico_en_logo_y_migas_de_fichas_y_guias(self):
        menu = '<nav id="site-nav" class="nav" aria-label="Principal"></nav>'
        pie = '<!-- pie-sitio:inicio --><!-- pie-sitio:fin -->'
        for ruta, prefijo in (("guias.html", ""), ("razas/ancona.html", "../"),
                              ("pollos/sasso.html", "../"), ("enfermedades/categoria/puesta.html", "../../")):
            with self.subTest(ruta=ruta):
                alias = prefijo + "index.html"
                cabecera = f'<a class="brand" href="{alias}">Granja Rentable</a>'
                miga = f'<li><a href="{alias}">Inicio</a></li>'
                otros = (f'<a href="{alias}#contenido">Inicio</a><a href="{alias}?q=aves">Inicio</a>'
                         f'<a href="{prefijo}normativa-avicola/index.html">Normativa</a>')
                original = cabecera + menu + miga + otros + pie
                salida, _ = generar.aplicar_menu(original, ruta, "", pie, True)
                self.assertIn('<a class="brand" href="/">Granja Rentable</a>', salida)
                self.assertIn('<li><a href="/">Inicio</a></li>' + otros, salida)
                self.assertEqual(generar.aplicar_menu(salida, ruta, "", pie, True)[0], salida)
        logo = '<a class="brand" href="index.html">Granja Rentable</a>'
        reservado, _ = generar.aplicar_menu(logo + menu + pie, "contacto.html", "", pie, True)
        self.assertIn(logo, reservado)

    def test_firma_en_pies_estaticos(self):
        cuerpo = "<main><p>Juan Pablo González</p><p>Equipo editorial</p></main>"
        for detalle in ("", ", creador educativo de avicultura"):
            with self.subTest(detalle=detalle):
                pie = '<footer class="foot"><p>Juan Pablo González' + detalle + '</p></footer>'
                esperado = pie.replace("Juan Pablo González", "Juan Pablo González García")
                def aplicar(texto):
                    return generar.aplicar_menu(texto, "descargas/index.html", "", "", True)[0]
                salida = aplicar(cuerpo + pie)
                self.assertEqual(salida, cuerpo + esperado)
                self.assertEqual(aplicar(salida), salida)

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        base(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_borrador_no_sale_y_el_menu_si(self):
        post(self.tmp, "2026-11-02-ovoscopia.md", borrador="true")
        errores = generar.generar(self.tmp)
        self.assertEqual(errores, [])
        self.assertFalse((self.tmp / "blog" / "ovoscopia.html").exists())
        indice = (self.tmp / "blog" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("ovoscopia", indice.lower())
        self.assertIn("Todavía no hay artículos", indice)
        self.assertNotIn("Imagen pendiente", indice)
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("https://granjarentable.com/blog/", sitemap)
        self.assertNotIn("ovoscopia", sitemap)
        self.assertNotIn("incubacion.html", sitemap)
        self.assertIn('content="noindex,follow"', indice)
        cat = (self.tmp / "blog" / "incubacion.html").read_text(encoding="utf-8")
        self.assertIn('content="noindex,follow"', cat)
        menu = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertNotIn(">Artículos<", menu)
        self.assertNotIn('href="blog/"', menu)
        self.assertIn(">Calculadoras y calendario<", menu)
        self.assertIn(f"css/estilo.css?v={generar.VERSION_ESTILO}", indice)
        self.assertIn(f"js/boot.js?v={generar.VERSION_ACTIVOS}", indice)
        self.assertIn(f"css/blog.css?v={generar.VERSION_BLOG_CSS}", indice)
        self.assertIn(f"js/blog.js?v={generar.VERSION_ACTIVOS}", indice)
        self.assertIn(f"js/config.js?v={generar.VERSION_PUBLICIDAD}", indice)
        self.assertEqual(indice.count('<div data-publicidad-discreta></div>'), 1)
        self.assertIn(f"js/app.js?v={generar.VERSION_PUBLICIDAD}", indice)
        self.assertIn(f"js/site.js?v={generar.VERSION_ACTIVOS}", indice)
        self.assertIn("<!-- menu:inicio -->", menu)
        self.assertIn('id="nav-herramientas"', menu)
        self.assertIn(">Herramientas<", menu)
        self.assertIn(">Calculadora de rentabilidad<", menu)
        self.assertIn(">Mi cuenta<", menu)
        self.assertNotIn("ad-inline", indice)
        self.assertNotIn("highperformanceformat", indice)
        self.assertNotIn("adsbygoogle", indice)

    def test_sin_borrador_cuenta_como_borrador(self):
        post(self.tmp, "2026-11-02-sin-clave.md")
        texto = (self.tmp / "_articulos" / "2026-11-02-sin-clave.md").read_text(encoding="utf-8")
        texto = "\n".join(linea for linea in texto.splitlines() if not linea.startswith("borrador:"))
        (self.tmp / "_articulos" / "2026-11-02-sin-clave.md").write_text(texto, encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertFalse((self.tmp / "blog" / "sin-clave.html").exists())

    def test_sin_imagen_no_escribe(self):
        post(self.tmp, "2026-11-02-sin-foto.md", imagen="", imagen_og="", borrador="false")
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        antes = (self.tmp / "_articulos" / "2026-11-02-sin-foto.md").read_text(encoding="utf-8")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertIn("sin imagen", errores[0].lower())
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")
        self.assertEqual((self.tmp / "_articulos" / "2026-11-02-sin-foto.md").read_text(encoding="utf-8"), antes)

    def test_medida_mala_y_html_y_enlace(self):
        post(self.tmp, "2026-11-02-malo.md", borrador="false",
             _cuerpo='Mira <script>alert(1)</script> y [fuera](https://ejemplo.com/a) y [curso](../curso.html).')
        webp(self.tmp / "img" / "blog" / "prueba.webp", 800, 400)
        errores = generar.generar(self.tmp)
        self.assertTrue(any("1200×675" in e for e in errores))
        webp(self.tmp / "img" / "blog" / "prueba.webp", 1200, 675)
        errores = generar.generar(self.tmp)
        self.assertEqual(errores, [])
        html = (self.tmp / "blog" / "malo.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>alert", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn('href="https://ejemplo.com/a" rel="noopener nofollow"', html)
        self.assertIn('href="../curso.html"', html)
        self.assertNotIn('href="../curso.html" rel="noopener nofollow"', html)
        self.assertIn("Juan Pablo González García", html)
        self.assertNotIn("Juan Pablo González<br>", html)
        self.assertIn('"@type":"Person"', html.replace(" ", ""))
        self.assertIn('"name":"JuanPabloGonzálezGarcía"', html.replace(" ", ""))
        indice = (self.tmp / "blog" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<p>Juan Pablo González García<br>", indice)
        self.assertIn('"author":{"@type":"Person","name":"JuanPabloGonzálezGarcía"}', indice.replace(" ", ""))
        self.assertIn("Granja Rentable", html)
        self.assertIn("BreadcrumbList", html)
        self.assertIn("<lastmod>2026-11-02</lastmod>", (self.tmp / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertIn('content="1200"', html)
        self.assertIn('content="630"', html)
        self.assertIn(">Artículos<", (self.tmp / "index.html").read_text(encoding="utf-8"))
        self.assertIn("https://granjarentable.com/blog/", (self.tmp / "sitemap.xml").read_text(encoding="utf-8"))

    def test_imagen_markdown_local_segura_y_rechazo_remoto(self):
        errores = []
        html = generar.markdown_a_html(
            "![Gallina en el gallinero](/img/blog/gallina.webp)", "prueba", errores)
        self.assertEqual(errores, [])
        self.assertIn('<img src="/img/blog/gallina.webp"', html)
        self.assertIn('alt="Gallina en el gallinero"', html)
        self.assertIn('loading="lazy"', html)

        errores = []
        html = generar.markdown_a_html(
            "![Imagen remota](https://ejemplo.test/foto.webp)", "prueba", errores)
        self.assertTrue(any("imagen inline inválida" in e for e in errores))
        self.assertNotIn("<img", html)

    def test_articulo_pilar_no_recibe_banners_ni_cierre_premium(self):
        slug = "por-que-mis-gallinas-no-ponen-huevos"
        original = '<main><p>Contenido educativo.</p></main>'
        salida = generar.colocar_banners(
            f"blog/{slug}.html", original, self.tmp, post={"slug": slug})
        self.assertEqual(salida, original)
        self.assertNotIn(slug, generar.CIERRES_TEMA)

    def test_titulo_de_video_opcional_y_escapado(self):
        nombre = "2026-11-02-prueba.md"
        pagina = self.tmp / "blog/prueba.html"
        post(self.tmp, nombre, video="B-Ad5BGl2jM", video_titulo="Agua & alimento")
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertIn('data-yt="B-Ad5BGl2jM" data-yt-title="Agua &amp; alimento"',
                      pagina.read_text(encoding="utf-8"))
        post(self.tmp, nombre, video="B-Ad5BGl2jM")
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertIn('data-yt="B-Ad5BGl2jM">', pagina.read_text(encoding="utf-8"))
        post(self.tmp, nombre, video_titulo="Agua")
        self.assertIn("video_titulo", str(generar.generar(self.tmp)))

    def test_articulo_publicado_entra_una_vez_en_sitemap(self):
        slug = "por-que-mis-gallinas-no-ponen-huevos"
        post(self.tmp, f"2026-12-21-{slug}.md", titulo="¿Por qué mis gallinas no ponen huevos?",
             descripcion="Guía práctica de revisión de la puesta.", categoria="ponedoras",
             fecha="2026-12-21", actualizado="2026-12-21", leccion="", producto="",
             relacionados=[], fuentes=["Fuente técnica"],
             _cuerpo="## Revisión inicial\n\nObserva el lote y registra los cambios.")
        self.assertEqual(generar.generar(self.tmp), [])
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        url = f"https://granjarentable.com/blog/{slug}.html"
        self.assertEqual(sitemap.count(f"<loc>{url}</loc>"), 1)

    def test_sitemap_conserva_guias_html_durante_dos_builds(self):
        rutas = generar.GUIAS_HTML_SITEMAP
        base = "https://granjarentable.com/"
        for rel in rutas:
            (self.tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.tmp / rel).write_text(
                f'<html><head><link href="{base}{rel}" rel="canonical">'
                '<meta name="robots" content="index,follow"></head></html>',
                encoding="utf-8")
        (self.tmp / "blog" / "archivo-privado.html").write_text(
            f'<link rel="canonical" href="{base}blog/archivo-privado.html">', encoding="utf-8")
        sm = self.tmp / "sitemap.xml"
        raza = base + "razas/penedesenca.html"
        xml = sm.read_text(encoding="utf-8").replace(
            "</urlset>", f"<url><loc>{raza}</loc></url></urlset>")
        sm.write_text(xml, encoding="utf-8")
        for _ in range(2):
            self.assertEqual(generar.generar(self.tmp), [])
            contenido = sm.read_text(encoding="utf-8")
            for url in [base + rel for rel in rutas] + [raza]:
                self.assertEqual(contenido.count(f"<loc>{url}</loc>"), 1)
            self.assertNotIn("archivo-privado", contenido)
        (self.tmp / rutas[0]).write_text(
            f'<link rel="canonical" href="{base}{rutas[0]}">'
            '<meta content="noindex, follow" name="googlebot">', encoding="utf-8")
        (self.tmp / rutas[1]).write_text(
            f'<link rel="canonical" href="{base}blog/otro.html">', encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        contenido = sm.read_text(encoding="utf-8")
        for rel in rutas[:2]:
            self.assertNotIn(rel, contenido)

    def test_sitemap_retira_tienda_y_producto_fisico(self):
        self.tmp.joinpath("sitemap.xml").write_text(
            "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
            "<url><loc>https://granjarentable.com/</loc></url>\n"
            "<url><loc>https://granjarentable.com/tienda/</loc></url>\n"
            "<url><loc>https://granjarentable.com/tienda/p/comedero-de-pedal/</loc></url>\n"
            "<url><loc>https://granjarentable.com/producto/viejo.html</loc></url>\n"
            "</urlset>\n",
            encoding="utf-8")
        post(self.tmp, "2026-11-02-ok.md", borrador="false")
        self.assertEqual(generar.generar(self.tmp), [])
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("https://granjarentable.com/tienda/</loc>", sitemap)
        self.assertNotIn("https://granjarentable.com/tienda/p/comedero-de-pedal/</loc>", sitemap)
        self.assertNotIn("https://granjarentable.com/producto/viejo.html", sitemap)

    def test_tres_posts_indexan_la_categoria(self):
        for i, dia in enumerate(("2026-11-01", "2026-11-02", "2026-11-03"), start=1):
            post(self.tmp, f"{dia}-salud-{i}.md", categoria="salud", fecha=dia, borrador="false",
                 titulo=f"Tema de salud número {i} para la granja",
                 producto="", leccion="", imagen=f"img/blog/s{i}.webp", imagen_og=f"img/blog/s{i}-og.webp")
        self.assertEqual(generar.generar(self.tmp), [])
        salud = (self.tmp / "blog" / "salud.html").read_text(encoding="utf-8")
        self.assertIn('content="index,follow"', salud)
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://granjarentable.com/blog/salud.html", sitemap)
        self.assertNotIn("incubacion.html", sitemap)
        incub = (self.tmp / "blog" / "incubacion.html").read_text(encoding="utf-8")
        self.assertIn("noindex,follow", incub)

    def test_tienda_ajena_y_vocabulario_no_publican(self):
        post(self.tmp, "2026-11-02-amazon.md", borrador="false",
             _cuerpo="Compralo en https://www.ebay.com/itm/1")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertFalse((self.tmp / "blog" / "amazon.html").exists())
        post(self.tmp, "2026-11-02-amazon.md", borrador="false",
             _cuerpo="Los pollos de carne comen mucho.")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("pollos de engorde" in e for e in errores))

    def test_termino_en_url_de_fuente_no_bloquea_texto_editorial(self):
        url = "https://mytexas.ag.tamu.edu/publications/the-home-broiler-flock/"
        post(self.tmp, "2026-11-02-fuente-tecnica.md", borrador="false",
             _cuerpo=f"Consulta [Texas A&M]({url}) sobre pollos de engorde.")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "fuente-tecnica.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{url}"', html)
        post(self.tmp, "2026-11-03-termino-visible.md", borrador="false",
             fecha="2026-11-03", _cuerpo="No uses la palabra broiler en el texto editorial.")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("pollos de engorde" in e for e in errores))

    def test_markdown_roto_no_toca_el_html(self):
        (self.tmp / "_articulos" / "roto.md").write_text("sin datos\n", encoding="utf-8")
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")

    def test_no_escribe_en_posts(self):
        post(self.tmp, "2026-11-02-ok.md", borrador="false")
        antes = {p.name: p.read_text(encoding="utf-8") for p in (self.tmp / "_articulos").glob("*.md")}
        self.assertEqual(generar.generar(self.tmp), [])
        despues = {p.name: p.read_text(encoding="utf-8") for p in (self.tmp / "_articulos").glob("*.md")}
        self.assertEqual(antes, despues)
        self.assertTrue((self.tmp / "blog" / "ok.html").is_file())
        self.assertNotIn("_articulos", (self.tmp / "blog" / "ok.html").read_text(encoding="utf-8"))

    def test_nojekyll_no_escribe(self):
        (self.tmp / ".nojekyll").write_text("", encoding="utf-8")
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        post(self.tmp, "2026-11-02-ok.md", borrador="false")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertIn(".nojekyll", errores[0])
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")

    def test_descripcion_seo_no_cambia_las_tarjetas_ni_el_buscador(self):
        nombre = "2026-11-02-resumen.md"
        resumen = "Resumen para las tarjetas."
        for valor in ("", "Detalle para la búsqueda externa."):
            with self.subTest(valor=valor):
                post(self.tmp, nombre, descripcion=resumen, descripcion_seo=valor)
                errores, archivos, _ = generar.planificar(self.tmp)
                self.assertEqual(errores, [])
                pagina = archivos["blog/resumen.html"]
                meta = valor or resumen
                for etiqueta in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
                    self.assertIn(f'<meta {etiqueta} content="{meta}">', pagina)
                self.assertIn(f'"description":"{meta}"', pagina)
                indice = archivos["blog/index.html"]
                self.assertIn(f"<p>{resumen}</p>", indice)
                self.assertIn(f'"descripcion":"{resumen}"', indice)
                if valor:
                    self.assertNotIn(valor, indice)

    def test_descripcion_seo_valida_longitud_y_marcas(self):
        for valor in ("D" * 151, "@@RAIZ@@"):
            with self.subTest(valor=valor[:8]):
                post(self.tmp, "2026-11-02-resumen.md", descripcion_seo=valor)
                errores, _, _ = generar.planificar(self.tmp)
                self.assertTrue(any("descripcion_seo" in e for e in errores), errores)

    def test_resumen_opcional_de_recursos_del_buscador(self):
        for extra, esperado in (("", "Meta"), (' data-descripcion-buscador=" "', "Meta"),
                                (' data-descripcion-buscador="Resumen"', "Resumen")):
            with self.subTest(extra=extra):
                datos = generar.DatosLectura()
                datos.feed(f'<meta name="description" content="Meta"{extra}>')
                datos.close()
                self.assertEqual(datos.descripcion, esperado)

    def test_titulo_y_descripcion_largos(self):
        post(self.tmp, "2026-11-02-largo.md", borrador="false",
             titulo="T" * 61,
             descripcion="Una frase de prueba para el generador de artículos.")
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertIn("61 caracteres", errores[0])
        self.assertIn("60", errores[0])
        self.assertNotIn("T" * 61, errores[0])
        self.assertNotIn("Traceback", errores[0])
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")
        post(self.tmp, "2026-11-02-largo.md", borrador="false",
             descripcion="D" * 151)
        errores = generar.generar(self.tmp)
        self.assertTrue(any("151 caracteres" in e and "150" in e for e in errores))
        self.assertTrue(all("D" * 20 not in e for e in errores))

    def test_marcas_y_enlaces_raros_no_dejan_rastro(self):
        post(self.tmp, "2026-11-02-marca.md", borrador="false",
             titulo_seo="@@RAIZ@@ secreto-unico")
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        errores = generar.generar(self.tmp)
        aviso = " ".join(errores)
        self.assertIn("marca reservada", aviso)
        self.assertNotIn("@@", aviso)
        self.assertNotIn("secreto-unico", aviso)
        self.assertNotIn("Traceback", aviso)
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")
        post(self.tmp, "2026-11-02-marca.md", borrador="false",
             _cuerpo="Mira [raro](\\\\evil.test) y [otro](http:evil.test/x).")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("no es válido" in e for e in errores))
        self.assertFalse(any("\\\\evil" in e or "http:evil" in e for e in errores))
        self.assertFalse((self.tmp / "blog" / "marca.html").exists())

    def test_tiendas_sin_punto_en_campos(self):
        (self.tmp / "blog" / "index.html").write_text("NO-TOCAR", encoding="utf-8")
        post(self.tmp, "2026-11-02-tienda.md", borrador="false",
             titulo_seo="Oferta eBay de la semana")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("eBay" in e for e in errores))
        self.assertFalse(any("Oferta" in e for e in errores))
        post(self.tmp, "2026-11-02-tienda.md", borrador="false",
             imagen_alt="Foto de un huevo y un anuncio de eBay al fondo")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("imagen_alt" in e for e in errores))
        post(self.tmp, "2026-11-02-tienda.md", borrador="false",
             fuentes=["nota interna campid 99"])
        errores = generar.generar(self.tmp)
        self.assertTrue(any("fuentes" in e for e in errores))
        self.assertEqual((self.tmp / "blog" / "index.html").read_text(encoding="utf-8"), "NO-TOCAR")

    def test_anuncios_siguen_el_interruptor(self):
        post(self.tmp, "2026-11-02-anuncio.md", borrador="false")
        (self.tmp / "js").mkdir()
        (self.tmp / "js" / "config.js").write_text("window.ads = { activo: false };\n", encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "anuncio.html").read_text(encoding="utf-8")
        indice = (self.tmp / "blog" / "index.html").read_text(encoding="utf-8")
        for pagina in (html, indice):
            self.assertNotIn("ad-inline", pagina)
            self.assertNotIn("highperformanceformat", pagina)
            self.assertNotIn("highrevenueformat", pagina)
            self.assertNotIn("adsbygoogle", pagina)
            self.assertNotIn("adsterra", pagina.lower())
        (self.tmp / "js" / "config.js").write_text("window.ads = { activo: true };\n", encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "anuncio.html").read_text(encoding="utf-8")
        self.assertIn('data-ad-size="banner"', html)
        self.assertIn('data-ad-size="rect"', html)
        self.assertNotIn("highperformanceformat", html)
        self.assertNotIn("highrevenueformat", html)
        self.assertNotIn("adsterra", html.lower())

    def test_titulo_final_no_pasa_de_60(self):
        largo = "Ovoscopia: cómo revisar los huevos en la incubadora"
        self.assertGreater(len(largo) + len(generar.SUFIJO_TITULO), 60)
        self.assertLessEqual(len(largo), 60)
        post(self.tmp, "2026-11-02-largo-title.md", borrador="false", titulo=largo, titulo_seo=largo)
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "largo-title.html").read_text(encoding="utf-8")
        titulo = html.split("<title>", 1)[1].split("</title>", 1)[0]
        self.assertEqual(titulo, largo)
        self.assertNotIn("Granja Rentable</title>", html.split("<title>", 1)[1][:80])
        self.assertLessEqual(len(titulo), 60)
        corto = "Huevos al trasluz"
        post(self.tmp, "2026-11-02-corto-title.md", borrador="false", titulo=corto, titulo_seo=corto,
             imagen="img/blog/corto.webp", imagen_og="img/blog/corto-og.webp")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "corto-title.html").read_text(encoding="utf-8")
        titulo = html.split("<title>", 1)[1].split("</title>", 1)[0]
        self.assertEqual(titulo, corto + " | Granja Rentable")
        self.assertLessEqual(len(titulo), 60)

    def test_premium_conserva_whatsapp(self):
        (self.tmp / "premium.html").write_text(
            '<link rel="stylesheet" href="css/estilo.css">\n'
            '<script src="js/boot.js"></script>\n'
            '<script src="js/config.js"></script>\n'
            '<script src="js/app.js?v=1"></script>\n'
            '<script src="js/site.js"></script>\n'
            '<nav id="site-nav" class="nav" aria-label="Principal">\n'
            '<a data-social="messenger" href="https://m.me/PENDIENTE"><span class="nav-label">Messenger</span></a>\n'
            '</nav>\n'
            '<p class="foot-brand">Sitio</p>\n<ul><li><a href="tienda.html">Tienda</a></li></ul>\n'
            '<li><a data-social="whatsapp" href="https://wa.me/34656267726">WhatsApp</a></li>\n'
            '<a class="wa-float" href="https://wa.me/34656267726">WhatsApp</a>\n',
            encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "premium.html").read_text(encoding="utf-8")
        self.assertIn("Messenger", html)
        self.assertIn("m.me/PENDIENTE", html)
        self.assertIn('data-social="whatsapp" href="https://wa.me/34656267726"', html)
        self.assertIn('<a class="wa-float" href="https://wa.me/34656267726">', html)
        self.assertIn(f"css/estilo.css?v={generar.VERSION_ESTILO}", html)
        self.assertIn(f"js/boot.js?v={generar.VERSION_ACTIVOS}", html)

    def test_piloto_no_activa_huecos_heredados(self):
        (self.tmp / "js").mkdir(exist_ok=True)
        (self.tmp / "js" / "config.js").write_text("window.ads = { activo: true, adsterraPilot: true };", encoding="utf-8")
        self.assertFalse(generar.anuncios_activos(self.tmp))
        html = generar.poner_version('<link href="css/inicio.css?v=antigua"><script src="js/hero.js?v=antigua"></script>')
        self.assertIn(f'css/inicio.css?v={generar.VERSION_CSS_PORTADA}"', html)
        self.assertIn(f'js/hero.js?v={generar.VERSION_PORTADA}"', html)

    def test_version_con_letras_se_sustituye(self):
        html = generar.poner_version('<link href="css/estilo.css?v=20261109a"><script src="js/app.js?v=1"></script>')
        self.assertIn(f"css/estilo.css?v={generar.VERSION_ESTILO}\"", html)
        self.assertIn(f"js/app.js?v={generar.VERSION_ACTIVOS}\"", html)
        self.assertNotIn("20261109a", html)

    def test_premium_real_conserva_whatsapp(self):
        html = (RAIZ / "premium.html").read_text(encoding="utf-8")
        self.assertIn('class="wa-float"', html)
        self.assertIn('data-social="whatsapp"', html)
        self.assertGreaterEqual(html.count("wa.me/34656267726"), 2)
        self.assertIn(f"js/config.js?v={generar.VERSION_ACTIVOS}", html)
        self.assertIn(f"js/app.js?v={generar.VERSION_ACTIVOS}", html)
        self.assertIn(f"js/site.js?v={generar.VERSION_ACTIVOS}", html)
        self.assertNotIn("js/app.js?v=1", html)

    def test_herramientas_marca_la_pagina_activa(self):
        (self.tmp / "calculadora.html").write_text(
            '<nav id="site-nav" class="nav" aria-label="Principal"><a href="curso.html">Curso</a></nav>\n'
            '<p class="foot-brand">Sitio</p>\n<ul><li><a href="tienda.html">Tienda</a></li></ul>\n',
            encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "calculadora.html").read_text(encoding="utf-8")
        self.assertIn('data-nav="herramientas" aria-current="page"', html)
        self.assertIn('data-nav="calculadora" aria-current="page"', html)

    def test_relacionados_elegidos_y_fecha_de_revision(self):
        post(self.tmp, "2026-11-02-alfa.md", titulo="Artículo alfa de incubación",
             titulo_seo="Artículo alfa de incubación",
             relacionados=["beta-prueba"])
        post(self.tmp, "2026-11-03-beta-prueba.md", titulo="Artículo beta de incubación",
             titulo_seo="Artículo beta de incubación", fecha="2026-11-03", actualizado="2026-11-08",
             imagen="img/blog/beta.webp", imagen_og="img/blog/beta-og.webp",
             leccion="", producto="")
        post(self.tmp, "2026-11-04-gamma.md", titulo="Artículo gamma de incubación",
             titulo_seo="Artículo gamma de incubación", fecha="2026-11-04",
             imagen="img/blog/gamma.webp", imagen_og="img/blog/gamma-og.webp",
             categoria="ponedoras")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "alfa.html").read_text(encoding="utf-8")
        self.assertLess(html.find("beta-prueba.html"), html.find("gamma.html"))
        beta = (self.tmp / "blog" / "beta-prueba.html").read_text(encoding="utf-8")
        self.assertIn("Revisado el 8 de noviembre de 2026", beta)
        post(self.tmp, "2026-11-05-roto.md", titulo="Artículo roto de incubación",
             titulo_seo="Artículo roto de incubación", relacionados=["no-existe"],
             imagen="img/blog/roto.webp", imagen_og="img/blog/roto-og.webp")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertIn("no-existe", errores[0])

    def test_titulo_aprobado_y_autor_del_post(self):
        titulo = "Agua para gallinas ponedoras: cuánto beben, qué bebedero elegir y cómo mantenerlo limpio"
        self.assertGreater(len(titulo), 60)
        self.assertLessEqual(len(titulo), 100)
        post(self.tmp, "2026-11-09-agua-gallinas-ponedoras-bebederos.md", borrador="false",
             titulo=titulo, titulo_seo=titulo, fecha="2026-11-09",
             autor="Equipo editorial de Granja Rentable",
             leccion="", producto="",
             _cuerpo="Visita [**www.granjarentable.com**](https://www.granjarentable.com) y la [guía](https://www.merckvetmanual.com/poultry/nutrition-and-management-poultry/nutritional-requirements-of-poultry).")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "agua-gallinas-ponedoras-bebederos.html").read_text(encoding="utf-8")
        self.assertIn(f"<title>{titulo}</title>", html)
        self.assertIn("9 de noviembre de 2026 · Equipo editorial de Granja Rentable", html)
        self.assertIn('"name":"Equipo editorial de Granja Rentable"', html)
        self.assertIn('<a href="https://www.granjarentable.com"><strong>www.granjarentable.com</strong></a>', html)
        self.assertIn('href="https://www.merckvetmanual.com/poultry/nutrition-and-management-poultry/nutritional-requirements-of-poultry" rel="noopener nofollow"', html)
        self.assertIn("Juan Pablo González García", html)
        post(self.tmp, "2026-11-02-otro-largo.md", borrador="false", titulo="T" * 61,
             imagen="img/blog/otro.webp", imagen_og="img/blog/otro-og.webp")
        errores = generar.generar(self.tmp)
        self.assertTrue(any("61 caracteres" in e and "60" in e for e in errores))

    def test_fin_faq_solo_delimita_la_respuesta_estructurada(self):
        texto = ("## Preguntas frecuentes\n\n### ¿Qué anoto?\n\nEl lote.\n\nLa fecha.\n"
                 "<!-- fin-faq -->\nMaterial de registro.\n\n- Cuaderno\n- Lápiz\n")
        self.assertEqual(generar.extraer_faq(texto), [("¿Qué anoto?", "El lote. La fecha.")])
        errores = []
        visible = generar.markdown_a_html(texto, "ejemplo.md", errores)
        original = generar.markdown_a_html(texto.replace("<!-- fin-faq -->", ""), "ejemplo.md", errores)
        self.assertEqual(errores, [])
        self.assertEqual(visible, original)
        self.assertIn("Cuaderno", visible)

    def test_lista_numerada_faq_noindex_y_scripts(self):
        post(self.tmp, "2026-11-09-pasos.md", borrador="false", leccion="", producto="",
             noindex=True,
             _cuerpo="## Preguntas frecuentes\n\n### ¿Hay que limpiar el bebedero?\n\nSí, cuando se vea sucio.\n\n## Pasos\n\n1. Vacía el agua.\n\n2. Lava el recipiente.\n")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "pasos.html").read_text(encoding="utf-8")
        self.assertIn('<ol class="steps">', html)
        self.assertIn("<li>Vacía el agua.</li>", html)
        self.assertIn("<li>Lava el recipiente.</li>", html)
        self.assertIn('"@type":"FAQPage"', html)
        self.assertIn("¿Hay que limpiar el bebedero?", html)
        self.assertIn('content="noindex,follow"', html)
        self.assertIn(f"js/app.js?v={generar.VERSION_ACTIVOS}", html)
        self.assertIn(f"js/site.js?v={generar.VERSION_ACTIVOS}", html)
        self.assertNotIn("catalogo.js", html)
        self.assertIn("quienes-somos.html#equipo-editorial", html)
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("https://granjarentable.com/blog/pasos.html", sitemap)
        self.assertIn("https://granjarentable.com/blog/", sitemap)
        indice = (self.tmp / "blog" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("pasos.html", indice)
        cat = (self.tmp / "blog" / "incubacion.html").read_text(encoding="utf-8")
        self.assertNotIn("pasos.html", cat)

    def test_marcar_lateral_no_repite_la_clase(self):
        repetida = '<main id="contenido" class="con-lateral con-lateral"><p>Texto</p></main>'
        una = generar.marcar_lateral(repetida, True)
        self.assertEqual(una.count("con-lateral"), 1)
        self.assertIn('<main id="contenido" class="con-lateral">', una)
        otra = generar.marcar_lateral('<main id="contenido" class="home-renovada con-lateral">', True)
        self.assertEqual(otra.count("con-lateral"), 1)
        self.assertIn('class="con-lateral home-renovada"', otra)
        sin_clase = generar.marcar_lateral('<main id="contenido">', True)
        self.assertIn('<main id="contenido" class="con-lateral">', sin_clase)
        portada = generar.marcar_lateral('<main id="contenido" class="home-renovada con-lateral">', False)
        self.assertNotIn("con-lateral", portada)
        self.assertIn('class="home-renovada"', portada)

    def test_ofertas_portada_respetan_curso_y_marcador_al_regenerar(self):
        original = ('<head></head><body><main><h1>Inicio</h1>'
                    '<a href="curso.html" data-inicio-curso>Empezar</a>'
                    '<section>Guías y vídeo</section><!-- inicio-ofertas -->'
                    '</main></body>')
        primero = generar.colocar_banners('index.html', original, RAIZ)
        segundo = generar.colocar_banners('index.html', primero, RAIZ)
        self.assertEqual(segundo.count('data-promo-carousel'), 1)
        self.assertLess(segundo.index('data-inicio-curso'), segundo.index('data-promo-carousel'))
        self.assertLess(segundo.index('Guías y vídeo'), segundo.index('data-promo-carousel'))
        self.assertRegex(segundo, r'<!-- inicio-ofertas -->\s*<section class="promo-carousel"')

    def test_ofertas_arriba_persisten_y_respetan_destinos(self):
        from html import unescape
        import json
        original = '<head></head><body><main><h1>Guía</h1></main></body>'
        primero = generar.colocar_banners('index.html', original, RAIZ)
        segundo = generar.colocar_banners('index.html', primero, RAIZ)
        self.assertEqual(segundo.count('data-promo-carousel'), 1)
        self.assertLess(segundo.index('</h1>'), segundo.index('banner-compacto'))
        self.assertNotIn('banner-franja', segundo)
        self.assertLess(segundo.index('</h1>'), segundo.index('data-promo-carousel'))
        self.assertNotRegex(segundo, r'<main>\s*<(?:section class="promo-carousel"|aside class="banner)')
        datos = json.loads(unescape(re.search(r'data-ofertas="([^"]+)"', segundo).group(1)))
        self.assertEqual(len({x['id'] for x in datos}), len(datos))
        self.assertTrue(all(x['tipo'] == 'ebook' for x in datos))
        self.assertTrue(any(x['href'].endswith('#pienso-hacer') for x in datos))
        for oferta in datos:
            self.assertTrue((RAIZ / oferta['imagen']).is_file())
            self.assertEqual((oferta["width"], oferta["height"]), generar.medida_webp(RAIZ / oferta["imagen"]))
        reserva = segundo.split("data-promo-items>", 1)[1].split("</aside>", 1)[0]
        self.assertIn(f'width="{datos[0]["width"]}" height="{datos[0]["height"]}"', reserva)
        self.assertIn('loading="lazy"', reserva)
        self.assertLess(segundo.index('js/ofertas.js'), segundo.index('js/registro-banners.js'))
        for archivo in ["ofertas.js", "registro-banners.js"]:
            self.assertIn(f"js/{archivo}?v={generar.VERSION_BANNERS}", segundo)
        antiguo = segundo.replace(f"js/registro-banners.js?v={generar.VERSION_BANNERS}", "js/registro-banners.js?v=antiguo")
        actualizado = generar.colocar_banners("index.html", antiguo, RAIZ)
        self.assertIn(f"js/registro-banners.js?v={generar.VERSION_BANNERS}", actualizado)
        self.assertNotIn("v=antiguo", actualizado)

    def test_miniatura_compacta_respeta_prioridad_de_la_portada(self):
        for rel in ("index.html", "app.html"):
            with self.subTest(rel=rel):
                html = generar.colocar_banners(rel, (RAIZ / rel).read_text(encoding="utf-8"), RAIZ)
                mini = re.search(r'<img class="banner-ebook-ilustracion"[^>]*>', html).group(0)
                self.assertEqual(len(re.findall(r'<img\b[^>]*fetchpriority="high"', html)), 1)
                self.assertIn('loading="eager"', mini)
                self.assertIn('sizes="96px"', mini)
                ruta = re.search(r' src="([^"]+)"', mini).group(1)
                ancho, alto = generar.medida_webp(RAIZ / ruta)
                self.assertIn(f'width="{ancho}" height="{alto}"', mini)

    def test_banners_dos_pasadas_identicas_byte_a_byte(self):
        # insertar_en antepone un salto a cada bloque; quitar_banners tiene
        # que consumir exactamente ese salto, o cada pasada gana una línea
        # en blanco en la unión. Los blancos editoriales se conservan.
        largo = "Texto útil de la primera sección para pasar del mínimo. " * 8
        cuerpo = (
            '<head></head><body><main>\n<h1>Guía</h1>\n<p>Intro breve.</p>\n'
            f'<h2>Primera</h2>\n<p>{largo}</p>\n'
            '<h2>Segunda</h2>\n<p>Más texto.</p>\n\n\n'
            '<div class="nota-editorial"><p>Nota</p></div>\n'
            '<h2>Tercera</h2>\n<p>Fin.</p>\n</main></body>')
        casos = [
            # Compacto de ebook y hueco del tercio; sin escaparate.
            ("guia-incubadora.html", cuerpo),
            # Ficha heredada, sin Amazon.
            ("razas/leghorn.html", cuerpo),
            # Portada con marcador: carrusel en su sitio.
            ("index.html", cuerpo.replace(
                '<h2>Tercera</h2>', '<!-- inicio-ofertas -->\n<h2>Tercera</h2>')),
            # Portada sin marcador: grupo y carrusel comparten punto.
            ("index.html", cuerpo),
            ("guias.html", cuerpo),
        ]
        for rel, original in casos:
            primero = generar.colocar_banners(rel, original, RAIZ)
            segundo = generar.colocar_banners(rel, primero, RAIZ)
            tercero = generar.colocar_banners(rel, segundo, RAIZ)
            self.assertIn("data-banner-ebook", primero, rel)
            self.assertEqual(segundo.encode("utf-8"), primero.encode("utf-8"), rel)
            self.assertEqual(tercero.encode("utf-8"), primero.encode("utf-8"), rel)
            self.assertIn('\n\n\n<div class="nota-editorial">', segundo, rel)

    def test_noindex_no_entra_en_relacionados(self):
        post(self.tmp, "2026-11-02-visible.md", borrador="false", leccion="", producto="",
             titulo="Artículo visible de incubación", titulo_seo="Artículo visible de incubación")
        post(self.tmp, "2026-11-03-oculto.md", borrador="false", noindex=True, leccion="", producto="",
             titulo="Artículo oculto de incubación", titulo_seo="Artículo oculto de incubación",
             fecha="2026-11-03", imagen="img/blog/oculto.webp", imagen_og="img/blog/oculto-og.webp",
             relacionados=["visible"])
        post(self.tmp, "2026-11-04-otro.md", borrador="false", leccion="", producto="",
             titulo="Otro artículo visible de salud", titulo_seo="Otro artículo visible de salud",
             fecha="2026-11-04", categoria="salud",
             imagen="img/blog/otro-salud.webp", imagen_og="img/blog/otro-salud-og.webp")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "visible.html").read_text(encoding="utf-8")
        self.assertNotIn("oculto.html", html)
        self.assertIn("otro.html", html)
        oculto = (self.tmp / "blog" / "oculto.html").read_text(encoding="utf-8")
        self.assertNotIn("oculto.html", oculto.split("Artículos relacionados", 1)[-1])

    def test_sin_adsense_y_banner_que_permanece(self):
        post(self.tmp, "2026-11-09-banner.md", borrador="false", leccion="", producto="",
             categoria="incubacion", titulo="Artículo con banner de incubación",
             titulo_seo="Artículo con banner de incubación")
        (self.tmp / "js").mkdir(exist_ok=True)
        (self.tmp / "js" / "config.js").write_text(
            'window.ads = { activo: false, amazonTag: "" };\n', encoding="utf-8")
        (self.tmp / "index.html").write_text(
            "<head><title>Inicio</title></head><body><main><p>Hola</p></main></body>",
            encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "banner.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("data-banner-ebook"), 1)
        self.assertIn('data-banner="ebook-empezar"', html)
        self.assertIn("Guía para empezar tu granja", html)
        self.assertIn("Compra ya", html)
        self.assertIn("3 USD", html)
        self.assertIn("Empieza tu granja con buen pie", html)
        self.assertNotIn("Empieza tu granja sin errores", html)
        self.assertRegex(html, r'<div class="banner-ebook-marca"><img src="[^"]*img/logo-oscuro\.svg" alt=""[^>]*><span>Granja Rentable</span>')
        self.assertIn('class="banner-ebook-marca"', html)
        self.assertIn("img/logo-oscuro.svg", html)
        self.assertIn("img/banners/banner-empezar.webp", html)
        self.assertIn('<div class="banner-ebook-texto">', html)
        self.assertNotIn('<span class="banner-ebook-texto">', html)
        self.assertIn('alt="Gallinero rojo con gallinas"', html)
        self.assertNotIn("Ilustración:", html)
        self.assertIn('loading="lazy"', html)
        self.assertIn("ebooks/?utm_source=granjarentable&amp;utm_medium=banner&amp;utm_campaign=ebook-empezar#guia-empezar", html)
        self.assertEqual(html.count("js/registro-banners.js"), 1)
        self.assertNotIn("adsbygoogle.js", html)
        self.assertNotIn("data-banner-amazon", html)
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "banner.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("data-banner-ebook"), 1)
        self.assertEqual(html.count("js/registro-banners.js"), 1)
        self.assertEqual(html.count("utm_campaign=ebook-empezar"), 1)
        self.assertNotIn("adsbygoogle.js", html)
        (self.tmp / "js" / "config.js").write_text(
            'window.ads = { activo: true, amazonTag: "" };\n', encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "banner.html").read_text(encoding="utf-8")
        self.assertNotIn("adsbygoogle.js", html)
        self.assertNotIn("ca-pub-5311145772953700", html)
        self.assertEqual(html.count("data-banner-ebook"), 1)
        self.assertNotIn("data-banner-amazon", html)
        (self.tmp / "js" / "config.js").write_text(
            'window.ads = { activo: true, amazonTag: "test-20" };\n', encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "banner.html").read_text(encoding="utf-8")
        self.assertNotIn("adsbygoogle.js", html)
        self.assertNotIn('data-banner-amazon', html)
        self.assertNotIn('tag=test-20', html)
        self.assertEqual(html.count("js/registro-banners.js"), 1)
        portada = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Ebooks de Granja Rentable", portada)
        self.assertIn("Ebooks de Granja Rentable · guías en PDF a 3 USD cada una", portada)
        self.assertNotRegex(portada, r"banner-ebook-guia[^<]*\d+ guías en PDF")
        self.assertIn("3 USD cada una", portada)
        self.assertNotIn("Pack de ebooks", portada)
        self.assertNotIn("desde 3 USD", portada)
        self.assertNotIn("Ebooks a 3 USD", portada)
        self.assertNotIn("adsbygoogle.js", portada)
        self.assertNotIn("ca-pub-5311145772953700", portada)
        self.assertIn('data-banner="ebook-pack"', portada)
        self.assertIn("Guías prácticas para tu granja", portada)
        self.assertNotIn("Empieza tu granja", portada.split("<div data-promo-items>", 1)[1].split("</aside>", 1)[0])
        self.assertIn('img/logo-oscuro.svg" alt=""', portada)
        self.assertIn("Compra ya", portada)
        self.assertIn("utm_campaign=ebook-pack", portada)
        self.assertEqual(portada.count("js/registro-banners.js"), 1)
        paginas = []
        for ruta in self.tmp.rglob("*.html"):
            rel = ruta.relative_to(self.tmp).as_posix()
            if rel.startswith(("blog/plantillas/", "blog/pruebas/")):
                continue
            texto = ruta.read_text(encoding="utf-8")
            if "banner-ebook" not in texto and "banner-amazon" not in texto:
                continue
            paginas.append(rel)
            self.assertEqual(texto.count("js/registro-banners.js"), 1, rel)
            self.assertNotIn("adsbygoogle", texto, rel)
            for aside in re.findall(r"<aside class=\"banner-(?:ebook|amazon)\"[^>]*>", texto):
                self.assertIn("data-banner=\"", aside, rel)
        self.assertIn("blog/banner.html", paginas)
        self.assertIn("index.html", paginas)
        clave, _tema = generar.ebook_y_amazon(
            "blog/criar-codornices-desde-cero.html",
            {"slug": "criar-codornices-desde-cero", "categoria": "ponedoras"})
        self.assertEqual(clave, "pack")

    def test_respuesta_opcional_antes_de_la_promocion(self):
        cuerpo = "## Inicio\n\nTexto.\n\n## Ejemplo\n\nEjemplo."
        post(self.tmp, "2026-11-02-agua.md", respuesta="Mide A & B.", _cuerpo=cuerpo)
        post(self.tmp, "2026-11-02-otro.md", _cuerpo=cuerpo)
        self.assertEqual(generar.generar(self.tmp), [])
        agua = (self.tmp / "blog/agua.html").read_text(encoding="utf-8")
        otro = (self.tmp / "blog/otro.html").read_text(encoding="utf-8")
        self.assertIn('<p class="post-respuesta">Mide A &amp; B.</p>', agua)
        self.assertLess(agua.index('class="post-respuesta"'), agua.index("data-banner-ebook"))
        self.assertIn('<details class="post-indice">', agua)
        self.assertIn('href="#apartado-ejemplo"', agua)
        self.assertNotIn('class="post-respuesta"', otro)
        self.assertIn('<details class="post-indice" open>', otro)

    def test_credito_bajo_la_foto(self):
        post(self.tmp, "2026-11-02-con-credito.md", borrador="false",
             imagen_credito=("Foto: Alex Ford, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), "
                             "[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Incubadora_(56).jpg)"))
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "con-credito.html").read_text(encoding="utf-8")
        self.assertIn("<figcaption>Foto: Alex Ford, ", html)
        self.assertIn(
            'href="https://creativecommons.org/licenses/by/2.0/" rel="license noopener" target="_blank">CC BY 2.0</a>',
            html)
        self.assertIn(
            'href="https://commons.wikimedia.org/wiki/File:Incubadora_(56).jpg" rel="noopener" target="_blank"',
            html)
        self.assertNotIn("<figcaption>", (self.tmp / "blog" / "index.html").read_text(encoding="utf-8"))
        post(self.tmp, "2026-11-03-url-con-broiler.md", borrador="false",
             imagen="img/blog/otra.webp", imagen_og="img/blog/otra-og.webp",
             imagen_credito=("Foto: Shadow Ayush, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), "
                             "[Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Broiler_chicks_around_a_week_old.jpg)"))
        self.assertEqual(generar.generar(self.tmp), [])
        html_url = (self.tmp / "blog" / "url-con-broiler.html").read_text(encoding="utf-8")
        self.assertIn("Broiler_chicks_around_a_week_old.jpg", html_url)
        self.assertIn("Foto: Shadow Ayush,", html_url)
        post(self.tmp, "2026-11-04-sin-pie.md", borrador="false",
             imagen="img/blog/pie.webp", imagen_og="img/blog/pie-og.webp")
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertNotIn("<figcaption>", (self.tmp / "blog" / "sin-pie.html").read_text(encoding="utf-8"))

    def test_banner_despues_del_titulo_y_como_maximo_tres(self):
        post(self.tmp, "2026-11-09-largo.md", borrador="false", leccion="", producto="",
             categoria="incubacion", titulo="Artículo largo de incubación con varios párrafos",
             titulo_seo="Artículo largo de incubación",
             _cuerpo=("Primer párrafo del texto.\n\nSegundo párrafo del texto.\n\n"
                      "Tercer párrafo del texto.\n\nCuarto párrafo del texto.\n"))
        (self.tmp / "js").mkdir(exist_ok=True)
        (self.tmp / "js" / "config.js").write_text(
            'window.ads = { activo: false, amazonTag: "test-20" };\n', encoding="utf-8")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "largo.html").read_text(encoding="utf-8")
        self.assertLess(html.index("</h1>"), html.index("data-banner"))
        self.assertNotRegex(html, r'<main[^>]*>\s*<(?:section class="promo-carousel"|aside class="banner)')
        self.assertIn('class="banner-ebook banner-compacto"', html)
        self.assertNotIn('banner-franja', html)
        self.assertIn('data-anuncios-arriba', html)
        self.assertIn('data-anuncio-tercio', html)
        self.assertIn('fetchpriority="high"', html)
        self.assertEqual(html.count('data-banner-ebook'), 1)
        self.assertEqual(len(re.findall(r'data-banner="', html)), 1)
        self.assertNotIn('data-banner-puesto="completo"', html)
        self.assertNotIn('data-banner-puesto="infeed"', html)
        self.assertNotIn('data-banner-puesto="franja"', html)
        self.assertNotIn('con-lateral', html)
        self.assertNotIn('<button', html[html.index('data-anuncios-arriba'):html.index('</div>', html.index('data-anuncios-arriba'))])
        self.assertNotIn("data-banner-amazon", html)
        self.assertLess(html.index('data-anuncios-arriba'), html.index('panel prose post-body'))
        self.assertLess(html.index('Segundo párrafo'), html.index('data-anuncio-tercio'))
        self.assertLess(html.index('data-anuncio-tercio'), html.index('Tercer párrafo'))
        self.assertIn("srcset=", html)
        self.assertIn("360w", html)
        self.assertIn("720w", html)
        self.assertIn("1200w", html)
        medio = html.split('<div class="panel prose post-body">', 1)[1].split('</div>', 1)[0]
        self.assertNotIn("data-banner", medio)
        self.assertEqual(generar.generar(self.tmp), [])
        otra = (self.tmp / "blog" / "largo.html").read_text(encoding="utf-8")
        self.assertEqual(otra.count("data-banner="), html.count("data-banner="))
        self.assertEqual(otra.count("data-banner="), 1)

    def test_sin_promociones_es_local_al_articulo(self):
        post(self.tmp, "2026-11-10-sin-promociones.md", sin_promociones=True, leccion="", producto="")
        post(self.tmp, "2026-11-11-con-promociones.md", leccion="", producto="")
        self.assertEqual(generar.generar(self.tmp), [])
        limpio = (self.tmp / "blog" / "sin-promociones.html").read_text(encoding="utf-8")
        normal = (self.tmp / "blog" / "con-promociones.html").read_text(encoding="utf-8")
        self.assertNotIn("banner-ebook", limpio)
        self.assertNotIn("promo-carousel", limpio)
        self.assertNotIn("data-anuncios-arriba", limpio)
        self.assertNotIn('href="/ebooks/', limpio)
        self.assertNotIn('href="../ebooks/', limpio)
        self.assertNotIn(">Ebooks<", limpio)
        self.assertNotIn("Ebooks y tienda", limpio)
        self.assertNotIn('aria-label="Abrir Tienda"', limpio)
        self.assertNotIn('href="/tienda/', limpio)
        self.assertNotIn('href="/afiliados.html"', limpio)
        self.assertNotIn('ventas@granjarentable.com', limpio)
        self.assertNotIn('condiciones-venta.html', limpio)
        self.assertIn("banner-ebook", normal)
        self.assertIn('href="/ebooks/', normal)

    def test_imagen_inline_local_y_sin_promociones(self):
        webp(self.tmp / "img" / "blog" / "inline.webp", 1200, 675)
        post(self.tmp, "2026-11-10-imagen-inline.md", borrador="false", leccion="", producto="",
             sin_promociones=True,
             _cuerpo=("Texto introductorio para comprobar el renderizado seguro de imágenes.\n\n"
                      "![Bolsa con granos y minerales separados junto a una báscula](../img/blog/inline.webp)"))
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "blog" / "imagen-inline.html").read_text(encoding="utf-8")
        self.assertIn('<img class="post-inline-image" src="../img/blog/inline.webp"', html)
        self.assertIn('alt="Bolsa con granos y minerales separados junto a una báscula"', html)
        self.assertNotIn("!<a href", html)
        self.assertNotIn("data-banner-ebook", html)
        self.assertNotIn("data-anuncio-tercio", html)

        post(self.tmp, "2026-11-11-imagen-remota.md", borrador="false", leccion="", producto="",
             _cuerpo=("Texto introductorio suficientemente largo para la prueba.\n\n"
                      "![Imagen externa con texto alternativo descriptivo](https://example.org/foto.webp)"))
        errores = generar.generar(self.tmp)
        self.assertTrue(any("imágenes inline solo pueden ser WebP locales" in e for e in errores))
        self.assertFalse((self.tmp / "blog" / "imagen-remota.html").exists())


    def test_imagen_markdown_local_segura_y_rechazo_remoto(self):
        errores = []
        html = generar.markdown_a_html(
            "![Gallinas en un gallinero](/img/blog/escena.webp)", "imagen.md", errores)
        self.assertFalse(errores)
        self.assertIn('src="/img/blog/escena.webp"', html)
        self.assertIn('alt="Gallinas en un gallinero"', html)
        self.assertIn('loading="lazy"', html)
        errores = []
        generar.markdown_a_html(
            "![Foto](https://ejemplo.invalid/foto.webp)", "imagen-remota.md", errores)
        self.assertTrue(any("imagen inline inválida" in e for e in errores))

    def test_sin_promociones_es_local_al_articulo(self):
        post(self.tmp, "2026-11-10-sin-promociones.md", sin_promociones=True, leccion="", producto="")
        post(self.tmp, "2026-11-11-con-promociones.md", leccion="", producto="")
        self.assertEqual(generar.generar(self.tmp), [])
        limpio = (self.tmp / "blog" / "sin-promociones.html").read_text(encoding="utf-8")
        normal = (self.tmp / "blog" / "con-promociones.html").read_text(encoding="utf-8")
        self.assertNotIn("banner-ebook", limpio)
        self.assertNotIn("promo-carousel", limpio)
        self.assertNotIn("data-anuncios-arriba", limpio)
        self.assertNotIn('href="/ebooks/', limpio)
        self.assertNotIn('href="../ebooks/', limpio)
        self.assertNotIn(">Ebooks<", limpio)
        self.assertNotIn("Ebooks y tienda", limpio)
        self.assertNotIn('href="tienda.html"', limpio)
        self.assertNotIn("Guías en PDF", limpio)
        self.assertIn("data-banner-ebook", normal)
        muestra = (
            '<a href="/afiliados.html">Afiliados</a><a href="/registro.html">Regístrate</a>'
            '<a href="/tienda/">Tienda</a><a href="https://amazon.example/item">Amazon</a>'
            '<a href="/calculadora.html">Calculadora</a>'
            '<section aria-labelledby="premium-titulo"><h2>Asesoramiento Premium</h2></section>'
            '<div class="foot-group"><p class="foot-brand">Guías en PDF</p><ul></ul></div>'
        )
        muestra_limpia = generar.quitar_promociones_articulo(muestra)
        for comercial in ("afiliados.html", "registro.html", "/tienda/", "amazon.example",
                          "premium-titulo", "Guías en PDF"):
            self.assertNotIn(comercial, muestra_limpia)
        self.assertIn('/calculadora.html', muestra_limpia)


class ConfiguracionReal(unittest.TestCase):
    """Amazon de relleno y Adsterra retirado sin huecos publicitarios heredados."""

    def test_amazon_y_adsterra_retirado_sin_huecos_heredados(self):
        self.assertEqual(generar.etiqueta_amazon(RAIZ), "granjarentabl-20")
        self.assertFalse(generar.anuncios_activos(RAIZ))
        config = (RAIZ / "js" / "config.js").read_text(encoding="utf-8").lower()
        self.assertNotIn("adsbygoogle", config)
        self.assertRegex(config, r"adsterrapilot\s*:\s*false")

    def test_guia_publica_con_ebook_y_sin_publicidad_de_tienda(self):
        origen = (RAIZ / "blog" / "incubacion-dia-a-dia.html").read_text(encoding="utf-8")
        html = generar.colocar_banners("blog/incubacion-dia-a-dia.html", origen, RAIZ)
        self.assertGreaterEqual(html.count("data-banner-ebook"), 1)
        self.assertLess(html.index("</h1>"), html.index("data-banner"))
        self.assertNotIn("data-banner-amazon", html)
        self.assertNotIn("adsbygoogle", html)
        self.assertNotIn("adsterra", html.lower())


if __name__ == "__main__":
    unittest.main()
