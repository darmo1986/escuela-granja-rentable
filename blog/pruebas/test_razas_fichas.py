"""Fichas de raza: fotos que existen, guía según la aptitud y catálogo sin datos inventados."""
import json
import re
import runpy
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
ROTAS = [
    "ameraucana", "ancona", "buckeye", "chantecler", "dominique",
    "dorking", "houdan", "islandesa", "polaca",
]
SIN_GUIA_EN_MAIN = [
    "cornish", "cubalaya", "delaware", "euskal-oiloa", "galina-de-mos",
    "penedesenca", "pita-pinta-asturiana", "utrerana",
]
NOTAS = ["cornish", "delaware", "galina-de-mos", "pita-pinta-asturiana", "utrerana"]


class RazasFichas(unittest.TestCase):
    def test_no_hay_src_webp_duplicado(self):
        generator = (ROOT / "_fuentes/razas/construir.py").read_text(encoding="utf-8")
        self.assertIn("if not nombre.lower().endswith(\".webp\")", generator)
        paginas = [ROOT / "razas.html", * (ROOT / "razas").glob("*.html")]
        for ruta in paginas:
            texto = ruta.read_text(encoding="utf-8")
            self.assertNotIn(".webp.webp", texto, ruta.name)
            for src in re.findall(r'src="(?:\.\./)?(img/[^"]+)"', texto):
                self.assertTrue((ROOT / src).is_file(), src)

    def test_las_nueve_fotos_apuntan_al_webp_real(self):
        for slug in ROTAS:
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            self.assertIn(f"../img/razas/{slug}.webp\"", html)
            self.assertIn(f"https://granjarentable.com/img/razas/{slug}.webp\"", html)
            self.assertTrue((ROOT / "img/razas" / f"{slug}.webp").is_file())
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        for slug in ROTAS:
            self.assertIn(f"img/razas/{slug}.webp\"", hub)

    def test_las_ocho_sin_guia_enlazan_ebooks(self):
        for slug in SIN_GUIA_EN_MAIN:
            cuerpo = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8").split("<main", 1)[1]
            self.assertIn("../ebooks/", cuerpo, slug)

    def test_las_notas_de_foto_pendiente_salen_del_texto(self):
        for slug in NOTAS:
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            self.assertNotIn("pendiente", html.lower(), slug)
        self.assertIn("raza-hueco", (ROOT / "razas/cornish.html").read_text(encoding="utf-8"))

    def test_temperamento_de_hamburgo_conserva_el_parrafo_original(self):
        construir = runpy.run_path(str(ROOT / "_fuentes/razas/construir.py"))
        fuente = (ROOT / "_fuentes/razas/fichas/hamburgo.md").read_text(encoding="utf-8")
        _, cuerpo = construir["frontmatter"](fuente)
        texto = construir["seccion"](cuerpo, ["Temperamento"])
        self.assertIn("independientes", texto)
        apartado = f"<h2>Temperamento</h2>\n<p>{texto}</p>"
        limpio = construir["sin_notas_de_foto"](cuerpo)
        self.assertIn(apartado, construir["md_a_html"](limpio))
        self.assertIn(apartado, (ROOT / "razas/hamburgo.html").read_text(encoding="utf-8"))

    def test_fotos_solo_con_contenido(self):
        cornish = (ROOT / "razas/cornish.html").read_text(encoding="utf-8")
        self.assertNotIn('<h2>Fotos</h2>\n<div class="raza-hueco"', cornish)
        delaware = (ROOT / "razas/delaware.html").read_text(encoding="utf-8")
        self.assertIn("<h2>Fotos</h2>\n<ul>", delaware)

    def test_tabla_y_filtro_espanol_usan_las_fichas(self):
        html = (ROOT / "razas.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('<th scope="row">'), 61)
        self.assertIn("Razas españolas y autóctonas", html)
        self.assertIn(">Euskal Oiloa</a></h3>\n<p class=\"raza-etiqueta\">", html)
        self.assertNotIn(">Cubalaya</a></h3>\n<p class=\"raza-etiqueta\">", html)
        self.assertNotIn(">Araucana</a></h3>\n<p class=\"raza-etiqueta\">", html)
        datos = json.loads((ROOT / "js/test-razas-datos.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))
        self.assertEqual(len(datos), 61)

    def test_como_mucho_dos_banners_y_youtube_solo_con_video(self):
        for ruta in (ROOT / "razas").glob("*.html"):
            if ruta.name == "huevos-por-color.html" or ruta.name.startswith("mejores-razas-"):
                continue
            html = ruta.read_text(encoding="utf-8")
            self.assertLessEqual(html.count("gr-banner-foto"), 2, ruta.name)
            self.assertIn("banner-ebooks-1200x300.webp", html)
            if "banner-youtube-1200x300.webp" in html:
                self.assertIn("youtube.com/watch?v=", html)
                self.assertNotIn("banner-premium-1200x300.webp", html)
            else:
                self.assertIn("banner-premium-1200x300.webp", html)
                self.assertIn("../premium.html", html)
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        self.assertIn("banner-raza-1200x300.webp", hub)
        self.assertIn('href="razas.html"', hub)

    def test_doce_fotos_reales_con_atribucion(self):
        esperadas = {
            "araucana": "Uikitireza",
            "rhode-island-red": "Dictouray at the English-language Wikipedia",
            "welsummer": "Josh Larios",
            "ameraucana": "Stevemneumann",
            "ancona": "Uikitireza",
            "ayam-cemani": "Aktron",
            "buckeye": "Melinda Sayler",
            "cornish": "Danbomaverick",
            "dominique": "JapanBreakfast at English Wikipedia",
            "dorking": "3268zauber",
            "islandesa": "Hetti2021",
            "polaca": "Peter Trimming",
        }
        for slug, autor in esperadas.items():
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            pie = html.split("<figcaption>", 1)[1].split("</figcaption>", 1)[0]
            self.assertIn(autor, pie)
            self.assertIn("commons.wikimedia.org", pie)
            self.assertIn("creativecommons.org/licenses/", pie)
            self.assertIn("No se ha recortado.", pie)
            self.assertNotIn("Envato", pie)
            self.assertIn(f'content="https://granjarentable.com/img/razas/{slug}.webp"', html)
            self.assertTrue((ROOT / "img/razas" / f"{slug}.webp").is_file())

    def test_el_catalogo_no_deja_el_credito_viejo_de_araucana(self):
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        self.assertNotIn("LeGrkery", hub)
        self.assertNotIn("Kopstudie_araucana_toeven", hub)
        self.assertNotIn('width="1285" height="964"', hub)
        usos = list(re.finditer(
            r'<img src="img/razas/araucana\.webp" width="(\d+)" height="(\d+)"',
            hub,
        ))
        self.assertGreaterEqual(len(usos), 2)
        for uso in usos:
            self.assertEqual((uso.group(1), uso.group(2)), ("1600", "1507"))
        self.assertGreaterEqual(hub.count("Uikitireza"), 2)
        self.assertGreaterEqual(hub.count("File:Poule araucana blanc.jpg"), 2)

    def test_houdan_y_pita_usan_las_fotos_aptas(self):
        houdan = (ROOT / "razas/houdan.html").read_text(encoding="utf-8")
        pie = houdan.split("<figcaption>", 1)[1].split("</figcaption>", 1)[0]
        self.assertIn("Daderot", pie)
        self.assertIn("publicdomain/zero/1.0", pie)
        self.assertIn("Willowbank", pie)
        self.assertIn("No se ha recortado.", pie)
        self.assertNotIn("P8016370", houdan)
        pita = (ROOT / "razas/pita-pinta-asturiana.html").read_text(encoding="utf-8")
        pie = pita.split("<figcaption>", 1)[1].split("</figcaption>", 1)[0]
        self.assertIn("Hector (Hectorpulliu)", pie)
        self.assertIn("File:2602_Pitapinta.JPG", pita)
        self.assertIn("sin ampliar ni recortar", pie)
        self.assertIn('width="800"', pita)
        self.assertNotIn("NO-APTO", pita)
        self.assertNotIn("Pitu_caleya", pita)

    def test_diecisiete_fichas_tienen_los_seis_apartados(self):
        slugs = [
            "ameraucana", "ancona", "buckeye", "chantecler", "cornish", "cubalaya",
            "delaware", "dominique", "dorking", "euskal-oiloa", "galina-de-mos",
            "houdan", "islandesa", "penedesenca", "pita-pinta-asturiana", "polaca", "utrerana",
        ]
        titulos = [
            "Carácter", "Aspecto físico", "Sensibilidad a enfermedades",
            "Para qué tipo de granjas se usa más", "Ventajas de criarla", "Desventajas o cuidados",
        ]
        self.assertEqual(len(slugs), 17)
        for slug in slugs:
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            for titulo in titulos:
                self.assertIn(f"<h3>{titulo}</h3>", html, slug)
            self.assertIn("no atribuye a la raza una enfermedad concreta", html)

    def test_caracter_solo_se_omite_si_el_parrafo_se_repite(self):
        construir = runpy.run_path(str(ROOT / "_fuentes/razas/construir.py"))
        render = construir["md_a_html"]
        for slug in SIN_GUIA_EN_MAIN:
            with self.subTest(slug=slug):
                fuente = (ROOT / "_fuentes/razas/fichas" / f"{slug}.md").read_text(encoding="utf-8")
                _, cuerpo = construir["frontmatter"](fuente)
                texto = construir["seccion"](cuerpo, ["Carácter"])
                pagina = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
                self.assertIn("<dt>Carácter</dt>", pagina)
                for html in (render(construir["sin_notas_de_foto"](cuerpo)), pagina):
                    self.assertNotIn("<h2>Carácter</h2>", html)
                    self.assertIn(f"<h3>Carácter</h3>\n<p>{texto}</p>", html)
                    self.assertEqual(html.count(f"<p>{texto}</p>"), 1)

        inicio = "## Carácter\n\nA\n\n## Grupo\n\n### Carácter\n\n"
        for resto in ("B", "A\n\nB"):
            self.assertIn("<h2>Carácter</h2>", render(inicio + resto + "\n\n### Otro"))

    def test_las_fuentes_son_enlaces_limpios(self):
        rotas = []
        for ruta in (ROOT / "razas").glob("*.html"):
            if ruta.name == "huevos-por-color.html" or ruta.name.startswith("mejores-razas-"):
                continue
            html = ruta.read_text(encoding="utf-8")
            if "](<a href=" in html or "[texto](" in html:
                rotas.append(ruta.name)
            self.assertNotIn("<h2>Seis apartados de la raza</h2>", html)
            self.assertIn("<h2>Cómo es la ", html)
        self.assertEqual(rotas, [])
        utrerana = (ROOT / "razas/utrerana.html").read_text(encoding="utf-8")
        self.assertIn(
            '<a href="https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/utrerana/datos_morfologicos" rel="nofollow noopener">Utrerana — datos morfológicos (MAPA)</a>',
            utrerana,
        )
        penedesenca = (ROOT / "razas/penedesenca.html").read_text(encoding="utf-8")
        self.assertIn(
            "https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/catalogo/raza-autoctona-en-peligro-de-extincion/aviar/penedesenca/documentacion/es_programadecriadelaraadegallinespenedesenca.pdf",
            penedesenca,
        )
        self.assertNotIn("tcm30-553530", penedesenca)
        self.assertIn("<h2>Cómo es la gallina Cuello desnudo</h2>", (ROOT / "razas/cuello-desnudo.html").read_text(encoding="utf-8"))
        self.assertIn("<h2>Cómo es la gallina de Mos</h2>", (ROOT / "razas/galina-de-mos.html").read_text(encoding="utf-8"))
        self.assertIn("<h2>Cómo es la gallina Faverolles</h2>", (ROOT / "razas/faverolles.html").read_text(encoding="utf-8"))
        self.assertIn("<h2>Cómo es la gallina de Hamburgo</h2>", (ROOT / "razas/hamburgo.html").read_text(encoding="utf-8"))
        self.assertIn("<h2>Cómo es la gallina New Hampshire</h2>", (ROOT / "razas/new-hampshire.html").read_text(encoding="utf-8"))
        self.assertIn("<h2>Cómo es la gallina islandesa</h2>", (ROOT / "razas/islandesa.html").read_text(encoding="utf-8"))

    def test_latam_y_huevos_por_color_solo_usan_lo_publicado(self):
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        bloque = hub.split('id="latinoamerica"', 1)[1].split("</section>", 1)[0]
        self.assertIn('href="razas/araucana.html"', bloque)
        self.assertIn('href="razas/cubalaya.html"', bloque)
        self.assertIn('href="razas/cuello-desnudo.html"', bloque)
        self.assertNotIn('href="razas/prat.html"', bloque)
        self.assertNotIn('Gallina del Prat', bloque)
        self.assertIn('href="criaderos.html#chile"', bloque)
        self.assertIn('href="criaderos.html#mexico"', bloque)
        self.assertNotIn("pais-0", bloque)
        self.assertIn("no tiene una sección de Cuba", bloque)
        self.assertNotIn("criadero de Araucana", bloque)
        self.assertIn('href="razas/huevos-por-color.html"', hub)
        guia = (ROOT / "razas/huevos-por-color.html").read_text(encoding="utf-8")
        self.assertIn("<title>Huevos por color: razas de gallina | Granja Rentable</title>", guia)
        self.assertIn('meta name="description"', guia)
        self.assertIn('"@type": "ItemList"', guia)
        self.assertIn("El tono varía", guia)
        self.assertIn("../ebooks/#alimenta-ponedoras", guia)
        self.assertIn("../blog/huevos-azules-verdes-razas.html", guia)
        self.assertEqual(guia.count("<h2>"), 5)
        self.assertIn(">Ameraucana</a>", guia)
        self.assertIn(">Marans</a>", guia)
        oscuro = guia.split('id="color-oscuro"', 1)[1].split("</section>", 1)[0]
        marron = guia.split('id="color-marron"', 1)[1].split("</section>", 1)[0]
        crema = guia.split('id="color-crema"', 1)[1].split("</section>", 1)[0]
        self.assertIn(">Orpington</a>", oscuro)
        self.assertIn("de claro a oscuro", oscuro)
        self.assertIn(">Jersey Giant</a>", marron)
        self.assertIn("De marrón oscuro a crema claro", marron)
        self.assertIn(">Chantecler</a>", crema)
        self.assertIn("matiz rosado", crema)
        criaderos = (ROOT / "criaderos.html").read_text(encoding="utf-8")
        for ancla in ("mexico", "argentina", "estados-unidos", "espana"):
            self.assertIn(f'id="{ancla}"', criaderos)
            self.assertIn(f'href="#{ancla}"', criaderos)
        self.assertNotIn('id="pais-0"', criaderos)
        self.assertNotIn('href="#pais-0"', criaderos)
        css = (ROOT / "css/estilo.css").read_text(encoding="utf-8")
        self.assertIn(".razas-tabla-wrap{display:block;overflow-x:auto", css)
        self.assertIn("contain:inline-size", css)
        self.assertNotIn("inteligencia artificial", guia.lower())
        for src in re.findall(r'src="(?:\.\./)?(img/[^"]+)"', guia):
            self.assertTrue((ROOT / src).is_file(), src)
        self.assertIn("Wikimedia Commons", guia)
        self.assertIn("<figcaption>", guia)
        self.assertIn("huevos-por-color.html", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
        medios = json.loads((ROOT / "_fuentes/razas/medios.json").read_text(encoding="utf-8"))
        for ruta in (ROOT / "razas").glob("*.html"):
            if ruta.name == "huevos-por-color.html" or ruta.name.startswith("mejores-razas-"):
                continue
            ficha = ruta.read_text(encoding="utf-8")
            if medios[ruta.stem].get("sin_color_documentado"):
                self.assertNotIn('href="huevos-por-color.html"', ficha, ruta.name)
            else:
                self.assertIn('href="huevos-por-color.html"', ficha, ruta.name)

    def test_lista_de_colores_sigue_la_primera_aparicion_de_cada_raza(self):
        guia = (ROOT / "razas/huevos-por-color.html").read_text(encoding="utf-8")
        bloques = re.findall(r'<script type="application/ld\+json">(.*?)</script>', guia, re.S)
        lista, = [dato for dato in map(json.loads, bloques) if dato.get("@type") == "ItemList"]
        self.assertEqual(lista["name"], re.search(r"<h1>(.*?)</h1>", guia).group(1))

        visibles = {}
        for grupo in re.findall(r'<section id="color-[^"]+">(.*?)</section>', guia, re.S):
            for ruta, nombre in re.findall(r'<li><a href="([^"]+)">([^<]+)</a>', grupo):
                visibles.setdefault(f"https://granjarentable.com/razas/{ruta}", nombre)
        self.assertTrue(visibles)
        self.assertEqual(lista["numberOfItems"], len(visibles))
        self.assertEqual(
            [(fila["position"], fila["url"], fila["name"]) for fila in lista["itemListElement"]],
            [(pos, url, nombre) for pos, (url, nombre) in enumerate(visibles.items(), 1)],
        )

    def test_galerias_solo_con_una_segunda_foto_verificada(self):
        medios = json.loads((ROOT / "_fuentes/razas/medios.json").read_text(encoding="utf-8"))
        con_galeria = {"araucana", "cubalaya", "delaware", "euskal-oiloa", "galina-de-mos", "penedesenca", "utrerana"}
        self.assertEqual(set(slug for slug, m in medios.items() if m.get("galeria")), con_galeria)
        criaderos = (ROOT / "criaderos.html").read_text(encoding="utf-8")
        self.assertIn("overflow-wrap:anywhere", criaderos)
        self.assertIn("Producciones Avícolas Centro Andinas (ELITTE)", criaderos)
        for slug, medio in medios.items():
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            if slug not in con_galeria:
                self.assertNotIn('class="raza-galeria"', html, slug)
                continue
            self.assertEqual(html.count('class="raza-galeria"'), 1, slug)
            self.assertNotIn("penedesenca-gallo.webp", html)
            self.assertNotIn("pita-pinta-gallo.webp", html)
            self.assertNotIn("NO-APTO", html)
            for foto in medio["galeria"]:
                self.assertIn(f'../img/razas/{foto["archivo"]}', html)
                self.assertTrue((ROOT / "img/razas" / foto["archivo"]).is_file())
                self.assertIn(foto["credito"]["licencia"], html)
                self.assertIn(foto["credito"]["fuente"], html)
                self.assertIn(foto["credito"]["autor"], html)

    def test_los_videos_externos_son_nocookie_y_lazy(self):
        import html as html_mod
        medios = json.loads((ROOT / "_fuentes/razas/medios.json").read_text(encoding="utf-8"))
        externos = [slug for slug, m in medios.items() if (m.get("youtube") or {}).get("externo")]
        self.assertEqual(len(externos), 46)
        for slug in externos:
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            vid = medios[slug]["youtube"]["id"]
            self.assertIn(f"https://www.youtube-nocookie.com/embed/{vid}?rel=0", html)
            self.assertIn('loading="lazy"', html)
            self.assertIn(f"https://www.youtube.com/watch?v={vid}", html)
            self.assertNotIn("nuestro vídeo", html)
            self.assertIn(f"Canal: {html_mod.escape(medios[slug]['youtube']['canal'])}", html)

    def test_seo_faq_cta_e_imagenes(self):
        import json as jsonlib
        titulos = []
        descripciones = []
        faq = {"leghorn", "rhode-island-red", "sussex", "australorp", "plymouth-rock", "orpington", "brahma", "marans", "araucana", "castellana-negra"}
        for ruta in (ROOT / "razas").glob("*.html"):
            if ruta.name == "huevos-por-color.html" or ruta.name.startswith("mejores-razas-"):
                continue
            html = ruta.read_text(encoding="utf-8")
            titulo = re.search(r"<title>(.*?)</title>", html).group(1)
            desc = re.search(r'<meta name="description" content="(.*?)"', html).group(1)
            self.assertLessEqual(len(titulo), 60, ruta.name)
            self.assertLessEqual(len(desc), 155, ruta.name)
            self.assertIn(f"https://granjarentable.com/razas/{ruta.name}", html)
            self.assertIn('property="og:image"', html)
            self.assertIn('name="twitter:card" content="summary_large_image"', html)
            self.assertIn('"name": "Razas"', html)
            for bloque in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
                jsonlib.loads(bloque)
            imgs = re.findall(r"<img\b[^>]*>", html)
            for img in imgs:
                self.assertIn("width=", img)
                self.assertIn("height=", img)
            self.assertIn("<h2>Ficha rápida</h2>", html, ruta.name)
            hero = re.search(r'<figure class="enf-fig raza-foto">\s*<img\b[^>]*>', html)
            self.assertIsNotNone(hero, ruta.name)
            self.assertNotIn('loading="lazy"', hero.group(0), ruta.name)
            self.assertIn('fetchpriority="high"', hero.group(0), ruta.name)
            self.assertIn('decoding="async"', hero.group(0), ruta.name)
            for img in imgs:
                if 'fetchpriority="high"' in img or img == imgs[0] or "logo-" in img:
                    continue
                self.assertIn('loading="lazy"', img, ruta.name)
            self.assertIn("utm_content=arriba", html)
            self.assertIn("utm_content=abajo", html)
            self.assertEqual(html.count("gr-cta-guia"), 2, ruta.name)
            parecidas = html.split("<h2>Razas parecidas</h2>", 1)[1].split("</ul>", 1)[0]
            self.assertEqual(parecidas.count("<li>"), 3, ruta.name)
            if ruta.stem in faq:
                self.assertIn('"@type": "FAQPage"', html)
                self.assertIn("<h2>Preguntas frecuentes</h2>", html)
            titulos.append(titulo)
            descripciones.append(desc)
        for slug, destino, otro in (
            ("leghorn", "#alimenta-ponedoras", "#guia-empezar"),
            # Desde el 15 dic 2026 las fichas de carne o doble propósito recomiendan
            # «Cómo hacer tu propio pienso», igual que su banner compacto.
            ("sussex", "#pienso-hacer", "#alimenta-ponedoras"),
            ("andaluza-azul", "#guia-empezar", "#alimenta-ponedoras"),
            ("australorp", "#alimenta-ponedoras", "#guia-empezar"),
        ):
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            # A common compact promotion can recommend a different ebook.
            # Only the two editorial CTAs and their matching photo banner must agree.
            ctas = re.findall(r'<p class="gr-cta-guia">.*?</p>', html)
            self.assertEqual(len(ctas), 2)
            self.assertTrue(all(destino in cta and otro not in cta for cta in ctas))
            banner = re.search(r'<p class="gr-banner-foto"><a href="([^"]+)"><img src="../img/banners/razas/banner-ebooks', html)
            self.assertIsNotNone(banner)
            self.assertTrue(banner[1].endswith(destino))
        for slug in ("ayam-cemani", "cubalaya", "sedosa-silkie"):
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            self.assertNotIn("carne o doble propósito", html, slug)
            self.assertIn("Para esta raza, la guía es", html, slug)
            self.assertIn("Para esta raza, sigue con la", html, slug)
        self.assertEqual(len(titulos), len(set(titulos)))
        self.assertEqual(len(descripciones), len(set(descripciones)))
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://granjarentable.com/razas/leghorn.html", sitemap)
        self.assertIn("https://granjarentable.com/razas/huevos-por-color.html", sitemap)
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://granjarentable.com/sitemap.xml", robots)

    def test_fechas_de_cada_ficha_en_json_ld_y_sitemap(self):
        mapa = ElementTree.parse(ROOT / "sitemap.xml")
        fechas = {url.findtext("{*}loc"): url.findtext("{*}lastmod")
                  for url in mapa.findall("{*}url")}
        for ruta in (ROOT / "_fuentes/razas/fichas").glob("*.md"):
            with self.subTest(ficha=ruta.stem):
                cabecera = ruta.read_text(encoding="utf-8").split("---", 2)[1]
                datos = dict(re.findall(r"^(fecha|actualizado): (\d{4}-\d{2}-\d{2})$", cabecera, re.M))
                modificada = datos.get("actualizado", datos["fecha"])
                ficha = (ROOT / "razas" / f"{ruta.stem}.html").read_text(encoding="utf-8")
                bloques = re.findall(r'<script type="application/ld\+json">(.*?)</script>', ficha, re.S)
                articulo, = [b for b in map(json.loads, bloques) if b.get("@type") == "Article"]
                self.assertEqual(articulo["datePublished"], datos["fecha"])
                self.assertEqual(articulo["dateModified"], modificada)
                self.assertLessEqual(datos["fecha"], modificada)
                self.assertEqual(fechas[f"https://granjarentable.com/razas/{ruta.stem}.html"], modificada)

    def test_brasil_fotos_con_credito_y_color_no_inventado(self):
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        area = hub.split('id="latinoamerica"', 1)[1].split("</section>", 1)[0]
        self.assertIn("raza3=peloco#comparar-razas", area)
        guia = (ROOT / "razas/huevos-por-color.html").read_text(encoding="utf-8")
        for slug in ("canela-preta", "caneluda-do-catole", "peloco"):
            self.assertIn(f'href="razas/{slug}.html"', area)
            ficha = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            self.assertIn("Débora Carvalho y Ronaldo Vasconcelos", ficha)
            self.assertIn("https://creativecommons.org/licenses/by/4.0/", ficha)
            self.assertIn("conserva el rótulo original", ficha)
            self.assertIn(f'https://granjarentable.com/razas/{slug}.html', ficha)
        self.assertNotIn("caneluda-do-catole.html", guia)
        self.assertIn("canela-preta.html", guia)
        self.assertIn("peloco.html", guia)
        araucana = (ROOT / "razas/araucana.html").read_text(encoding="utf-8")
        self.assertIn("Mónica Gandarillas", araucana)
        self.assertIn('href="../criaderos.html#chile"', araucana)
        self.assertIn('"dateModified": "2026-12-03"', araucana)

    def test_dos_razas_nuevas_con_foto_real_y_sin_notas_internas(self):
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        cara = (ROOT / "razas/espanola-cara-blanca.html").read_text(encoding="utf-8")
        self.assertIn("no figura en el listado en línea del catálogo del MAPA", cara)
        self.assertIn("White-faced-black-spanish.jpg", cara)
        self.assertIn("licenses/by-sa/3.0", cara)
        self.assertIn("Galloramenu", cara)
        i = hub.find('<h3><a href="razas/espanola-cara-blanca.html">')
        eti = hub[hub.rfind('data-fichas-etiquetas="', 0, i):i].split('"', 2)[1]
        self.assertEqual(eti, "puesta")
        bresse = (ROOT / "razas/bresse.html").read_text(encoding="utf-8")
        self.assertIn("Bresse-Gauloise_noire.jpg", bresse)
        self.assertIn("licenses/by-sa/4.0", bresse)
        self.assertIn("Uikitireza", bresse)
        self.assertNotIn("youtube-nocookie.com", cara)
        self.assertIn("youtube-nocookie.com/embed/5XvIrPlmqIA", bresse)

    def test_las_fotos_de_envato_llevan_el_mismo_credito(self):
        medios = json.loads((ROOT / "_fuentes/razas/medios.json").read_text(encoding="utf-8"))
        frase = "Envato Elements (licencia de uso)."
        vistos = 0
        for slug, medio in medios.items():
            html = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            if medio.get("credito", {}).get("envato"):
                vistos += 1
                self.assertIn(f"Foto: {frase}", html, slug)
                self.assertNotIn("P020", html, slug)
            else:
                pie = html.split('<figure class="enf-fig raza-foto">', 1)[1].split("</figure>", 1)[0]
                self.assertNotIn("Envato", pie, slug)
            if (medio.get("video_credito") or {}).get("envato"):
                vistos += 1
                self.assertIn(f"Vídeo: {frase}", html, slug)
        self.assertEqual(vistos, 13)
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        self.assertEqual(hub.count("Foto: Envato Elements (licencia de uso)."), 8)
        for slug in ("negra-inta", "langshan", "rhode-island-white"):
            self.assertFalse((ROOT / "razas" / f"{slug}.html").exists(), slug)
            self.assertNotIn(f"razas/{slug}.html", hub, slug)

    def test_el_html_publico_no_muestra_notas_internas(self):
        frases = ("Sin dato fiable", "Sin foto verificada", "Sin foto libre que lo identifique", "Sin cifra fiable")
        saltar = {".git", "node_modules", "__pycache__"}
        vistos = 0
        for ruta in ROOT.rglob("*.html"):
            if saltar.intersection(ruta.parts):
                continue
            vistos += 1
            html = ruta.read_text(encoding="utf-8")
            for frase in frases:
                self.assertNotIn(frase, html, f"{ruta.relative_to(ROOT)}: {frase}")
        self.assertGreater(vistos, 50)
        self.assertNotIn("Sin dato fiable", (ROOT / "pollos/ross-708.html").read_text(encoding="utf-8"))
        self.assertNotIn("<h2>Carácter</h2>", (ROOT / "pollos/ross-708.html").read_text(encoding="utf-8"))

    def test_ninguna_ficha_muestra_notas_internas(self):
        textos = [(ROOT / "razas.html").read_text(encoding="utf-8")]
        textos += [r.read_text(encoding="utf-8") for r in (ROOT / "razas").glob("*.html")]
        for html in textos:
            for frase in ("Sin dato fiable", "Sin foto verificada", "Sin foto real verificada"):
                self.assertNotIn(frase, html, frase)
        for html in textos[1:]:
            if "<h2>Ficha rápida</h2>" not in html:
                continue
            rapida = html.split("<h2>Ficha rápida</h2>", 1)[1].split("</dl>", 1)[0]
            self.assertNotIn("<dd></dd>", rapida)

    def test_extractos_visibles_de_razas_sin_recortes(self):
        construir = runpy.run_path(str(ROOT / "_fuentes/razas/construir.py"))
        medios = json.loads((ROOT / "_fuentes/razas/medios.json").read_text(encoding="utf-8"))
        fichas = []
        for ruta in sorted((ROOT / "_fuentes/razas/fichas").glob("*.md")):
            datos, cuerpo = construir["frontmatter"](ruta.read_text(encoding="utf-8"))
            slug = datos["slug"]
            fichas.append((slug, datos, cuerpo))
            rapida = construir["ficha_rapida_html"](cuerpo)
            self.assertNotIn("…", rapida, slug)
            publicada = (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8")
            bloque = publicada.split("<h2>Ficha rápida</h2>", 1)[1].split("</dl>", 1)[0]
            self.assertNotIn("…", bloque, slug)
        hub = (ROOT / "razas.html").read_text(encoding="utf-8")
        for nombre in ("tabla_catalogo", "comparador_html"):
            bloque = construir[nombre](fichas, medios).split("<aside", 1)[0]
            self.assertNotIn("…", bloque, nombre)
            self.assertIn(bloque.strip(), hub, nombre)

    def test_experiencia_conserva_los_matices_de_la_ficha(self):
        construir = runpy.run_path(str(ROOT / "_fuentes/razas/construir.py"))
        for slug, matiz in (("new-hampshire", "si se elige una estirpe mansa"),
                            ("rhode-island-red", "con niños hay que vigilar a los gallos")):
            ruta = ROOT / "_fuentes/razas/fichas" / f"{slug}.md"
            _, cuerpo = construir["frontmatter"](ruta.read_text(encoding="utf-8"))
            rapida = construir["ficha_rapida_html"](cuerpo)
            dato = re.search(r"<dt>Principiantes</dt><dd>(.*?)</dd>", rapida).group(1)
            self.assertIn(matiz, dato)
            self.assertIn(dato, cuerpo)
            self.assertIn(rapida.strip(), (ROOT / "razas" / f"{slug}.html").read_text(encoding="utf-8"))

    def test_la_barra_movil_cabe_en_una_fila(self):
        css = (ROOT / "css/inicio.css").read_text(encoding="utf-8")
        self.assertIn("flex-wrap:nowrap", css)
        self.assertIn("max-width:430px", css)


if __name__ == "__main__":
    unittest.main()
