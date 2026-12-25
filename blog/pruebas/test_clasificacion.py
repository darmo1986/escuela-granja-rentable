"""Prueba las fuentes y la salida del generador en memoria. No modifica la web."""
import json
import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "blog"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import generar as g


def indice(html):
    return json.loads(re.search(r'data-blog-indice>(.*?)</script>', html, re.S)[1])


class Etiquetas(unittest.TestCase):
    def test_formato_anterior_y_campos_incompletos(self):
        from tempfile import TemporaryDirectory
        from test_generar import base, post
        with TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            base(raiz)
            nombre = "2026-11-02-archivo.md"
            post(raiz, nombre)
            errores, salida, _ = g.planificar(raiz)
            self.assertFalse(errores)
            self.assertIn("Otras lecturas", salida["blog/incubacion.html"])
            vacia = salida["blog/salud.html"]
            self.assertIn('content="noindex,follow"', vacia)
            self.assertIn('content="0;url=/blog/"', vacia)
            self.assertNotIn("data-blog-indice", vacia)
            self.assertNotIn("/blog/salud.html", salida["sitemap.xml"])
            post(raiz, nombre, nivel="inicio")
            errores, salida, _ = g.planificar(raiz)
            self.assertTrue(any("falta especies" in e for e in errores), errores)
            self.assertEqual(salida, {})

    def test_validacion(self):
        legado = dict(especies=["pollos"], temas=["manejo", "salud"], nivel="inicio")
        self.assertEqual(g.clasificar({}, "post", legado), legado)
        self.assertEqual(g.clasificar({"nivel": "mediana"}, "post", legado)["nivel"], "mediana")
        self.assertFalse(g.clasificar({}, "borrador")["temas"])
        for error in ({}, {"especies": "pollos"}, {"especies": ["ave"]}, {"nivel": ["todos"]},
                      {"nivel": "profesional"}, {"temas": []}, {"temas": ["salud", "salud"]},
                      {"temas": ["salud", "empezar", "instalaciones", "manejo"]}):
            with self.subTest(error=error), self.assertRaises(g.Fallo):
                g.clasificar(error, "post", legado if error else None, exigir=True)

    def test_relacionados_con_orden_editorial(self):
        def post(slug, **cambios):
            return {**dict(slug=slug, categoria="salud", especies=["pollos"],
                           temas=["manejo"], nivel="todos", publicar=True), **cambios}
        origen = post("a", relacionados=["b"])
        candidatos = [origen, post("d", especies=["codornices"], temas=["instalaciones"]),
                      post("c", categoria="engorde"), post("b", temas=["material"]),
                      post("retirado", noindex=True), post("borrador", publicar=False)]
        self.assertEqual([p["slug"] for p in g.relacionados(origen, candidatos)], ["b", "c", "d"])

    def test_filtros_vacios_y_noindex(self):
        post = dict(slug="codorniz", titulo="Codorniz", descripcion="Alojamiento",
                    categoria="codornices", especies=["codornices"], temas=["instalaciones"],
                    nivel="pequena", publicar=True)
        salida = g.buscador_blog([post, {**post, "slug": "otro", "noindex": True, "especies": ["patos"]}])
        self.assertIn("Pequeña explotación", salida)
        self.assertNotIn("Gran explotación", salida)
        self.assertNotIn("Patos", salida)
        self.assertNotIn("Pavos", salida)
        self.assertEqual(len(indice(salida)), 1)

    def test_navegacion_sin_categorias_vacias(self):
        menu = g.categorias_nav("", [{"categoria": "engorde"}])
        self.assertIn("Pollos de engorde (1)", menu)
        self.assertNotIn("(0)", menu)
        self.assertEqual(menu.count("href="), 2)

    def test_navegacion_profesional_sin_javascript(self):
        self.assertEqual(g.ruta_profesional([]), "")
        datos = [
            {"titulo": "Zona", "href": "/zona-academica-avicola/"},
            {"titulo": "A < B", "href": "/datos-del-lote/"},
            {"titulo": "Alimentación", "href": "/material-profesional/alimentacion-automatica.html"},
            {"titulo": "Clima", "href": "/material-profesional/clima-de-nave.html"}
        ]
        nav = g.ruta_profesional(datos)
        self.assertEqual(nav.count("<li>"), 3)
        self.assertIn('<h2 id="rutas-profesionales">Material y equipos · Datos del lote · Zona académica</h2>', nav)
        solo_zona = g.ruta_profesional(datos[:1])
        self.assertIn('<h2 id="rutas-profesionales">Zona académica</h2>', solo_zona)
        self.assertLess(nav.index("Alimentación"), nav.index("A &lt; B"))
        self.assertLess(nav.index("A &lt; B"), nav.index(">Zona</a>"))
        self.assertNotIn("Clima", nav)
        self.assertEqual(g.ruta_profesional(datos, "codornices").count("<li>"), 3)
        self.assertFalse(g.ruta_profesional(datos, "gallos"))

    def test_recursos_excluidos(self):
        pagina = '<link rel="canonical" href="' + g.SITIO + '/razas/prueba.html"><h1>Raza</h1>'
        for extra in ('<meta name="robots" content="noindex">', '<meta http-equiv="refresh" content="0">'):
            datos = g.recursos_busqueda(RAIZ, {"razas/prueba.html": pagina + extra, "tienda/x.html": pagina})
            self.assertFalse(any(f["href"] == "/razas/prueba.html" for f in datos))


    def test_serie_profesional_solo_si_es_publica(self):
        for rel, (grupo, especies, temas, niveles) in g.PROFESIONALES.items():
            url = g.SITIO + "/" + rel
            if rel.startswith(("datos-del-lote/", "zona-academica-avicola/")):
                url = url[:-10]
            pagina = f'<link rel="canonical" href="{url}"><h1>Lectura</h1>'
            texto = "<urlset><url><loc>" + url + "</loc></url></urlset>"
            for extra, cantidad in (("", 1), ('<meta name="robots" content="noindex,follow">', 0),
                                    ('<meta http-equiv="refresh" content="0">', 0)):
                recursos = g.recursos_busqueda(RAIZ, {rel: pagina + extra})
                limpio, altas = g.sitemap_profesional(texto, recursos)
                self.assertEqual(g.actualizar_sitemap(limpio, altas).count(url), cantidad)
                nav = g.ruta_profesional(recursos)
                self.assertEqual(nav.count('href="' + url[len(g.SITIO):] + '"'), cantidad)
                if cantidad:
                    lectura = next(f for f in recursos if g.SITIO + f["href"] == url)
                    self.assertEqual(lectura["nivel"], [g.NIVELES[n] for n in niveles])
                    self.assertEqual(lectura["especies"], [g.ESPECIES[n] for n in especies])


class Salida(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.posts, errores = g.cargar_posts(RAIZ, False)
        if errores:
            raise AssertionError(errores)
        errores, cls.archivos, _ = g.planificar(RAIZ)
        if errores:
            raise AssertionError(errores)
        cls.indice = indice(cls.archivos["blog/index.html"])
        cls.rutas = {f["href"] for f in cls.indice}

    def test_cobertura_y_migas(self):
        self.assertEqual(len(self.rutas), len(self.indice))
        self.assertEqual(len(g.CATS), 8)
        for post in self.posts:
            ruta = g.url_post(post["slug"])
            if post["noindex"] or not post["publicar"]:
                self.assertNotIn(ruta, self.rutas)
                continue
            self.assertTrue(post["nivel"] and post["especies"] and post["temas"], ruta)
            self.assertIn(ruta, self.rutas)
            categoria = "/blog/" + g.CATS[post["categoria"]]["slug"] + ".html"
            pagina = self.archivos[ruta[1:]]
            self.assertIn(f'<link rel="canonical" href="{g.SITIO}{ruta}">', pagina)
            self.assertIn(f'<span aria-current="page">{g.esc(post["titulo"])}</span>', pagina)
            bloques = [json.loads(b) for b in re.findall(r'application/ld\+json">(.*?)</script>', pagina, re.S)]
            migas = next(b["itemListElement"] for b in bloques if b["@type"] == "BreadcrumbList")
            self.assertEqual([p["item"] for p in migas],
                             [g.SITIO + r for r in ["/", "/blog/", categoria, ruta]])
            self.assertEqual([p["position"] for p in migas], [1, 2, 3, 4])
            categoria_html = self.archivos[categoria[1:]]
            self.assertEqual(categoria_html.count(f'<h3><a href="{ruta}">'), 1, ruta)
            self.assertEqual(categoria_html.count("data-blog-indice>"), 1)

    def test_guias_visibles_y_canonicas(self):
        directorio = self.archivos["guias.html"]
        tarjetas = re.findall(r'<a[^>]* data-guide href="([^"]+)"', directorio)
        self.assertIn(f">{len(tarjetas)} guías disponibles</p>", directorio)
        self.assertEqual(len(tarjetas), len(set(tarjetas)))
        mapa = [e.text for e in ElementTree.fromstring(self.archivos["sitemap.xml"]).findall(".//{*}loc")]
        for rel in g.PROFESIONALES:
            if rel not in self.archivos:
                continue
            with self.subTest(ruta=rel):
                self.assertEqual(g.clave_nav(rel), "guias")
                html = self.archivos[rel]
                meta = g.DatosLectura()
                meta.feed(html)
                meta.close()
                self.assertEqual(len(meta.canonicals), 1)
                url = meta.canonicals[0]
                local = url.removeprefix(g.SITIO + "/")
                cantidad = int(not meta.noindex and not meta.redirige)
                self.assertEqual(tarjetas.count(local), cantidad)
                self.assertEqual(mapa.count(url), cantidad)
                self.assertEqual(sum(f["href"] == "/" + local for f in self.indice), cantidad)
                self.assertEqual(html.count('data-nav="guias" aria-current="page"'), 1)
                if rel.endswith("/index.html"):
                    alias = rel if local != rel else rel[:-10]
                    self.assertNotIn(g.SITIO + "/" + alias, mapa)

    def test_recursos_reales_y_sitemap_limpio(self):
        for ruta in (*g.GUIAS_HEREDADAS, "guias.html", "calculadoras.html", "normativa-avicola/index.html",
                     "razas.html"):
            self.assertIn("/" + ruta, self.rutas)
        salud = json.loads((RAIZ / "_fuentes/enfermedades/articulos.json").read_text(encoding="utf-8"))
        if salud.get("indexacionVerificada") is False:
            self.assertIs(salud.get("indexacionClinica"), False)
            self.assertNotIn("/enfermedades.html", self.rutas)
        else:
            self.assertIn("/enfermedades.html", self.rutas)
        xml = ElementTree.fromstring(self.archivos["sitemap.xml"])
        for loc in xml.findall(".//{*}loc"):
            if loc.text.startswith(g.SITIO + "/blog/"):
                self.assertNotIn("?", loc.text)
                self.assertNotIn("#", loc.text)


if __name__ == "__main__":
    unittest.main()
