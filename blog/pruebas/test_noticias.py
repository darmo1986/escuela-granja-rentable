#!/usr/bin/env python3
"""Pruebas de la sección Noticias (_noticias/). No publican nada en el sitio."""
import importlib.util
import json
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
    (tmp / "_noticias").mkdir(parents=True)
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
        "<!-- inicio-noticias:inicio -->\n<!-- inicio-noticias:fin -->\n"
        "<!-- inicio-articulos:inicio -->\n<!-- inicio-articulos:fin -->\n"
        "<p class=\"foot-brand\">Sitio</p>\n<ul><li><a href=\"tienda.html\">Tienda</a></li></ul>\n",
        encoding="utf-8")
    return tmp


def noticia(tmp, nombre, **cambios):
    datos = {
        "titulo": "El pienso de ponedoras sube esta semana",
        "descripcion": "Qué ha pasado con el precio del pienso y qué puede hacer el pequeño criador esta semana.",
        "fecha": "2026-12-19",
        "borrador": "false",
        "imagen": "img/blog/noticia-pienso-sube.webp",
        "imagen_alt": "Sacos de pienso apilados junto al comedero de un gallinero pequeño",
        "imagen_og": "img/blog/noticia-pienso-sube-og.webp",
        "fuentes": ["Boletín de precios de prueba"],
    }
    cuerpo = cambios.pop("_cuerpo", "Lo que ha pasado, en dos frases claras.\n\n## Qué hacer\n\nEl consejo práctico.")
    datos.update(cambios)
    if datos.get("imagen") and not (tmp / datos["imagen"]).is_file():
        webp(tmp / datos["imagen"], 1200, 675)
    if datos.get("imagen_og") and not (tmp / datos["imagen_og"]).is_file():
        webp(tmp / datos["imagen_og"], 1200, 630)
    lineas = ["---"]
    for clave, valor in datos.items():
        if clave == "fuentes":
            lineas.append("fuentes:")
            for item in valor:
                lineas.append(f'  - "{item}"')
        elif clave in ("fecha", "borrador"):
            lineas.append(f"{clave}: {valor}")
        else:
            lineas.append(f"{clave}: {json.dumps(valor, ensure_ascii=False)}")
    lineas.append("---")
    lineas.append("")
    lineas.append(cuerpo)
    (tmp / "_noticias" / nombre).write_text("\n".join(lineas) + "\n", encoding="utf-8")


class Noticias(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        base(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_sin_noticias_indice_honesto_y_portada_con_bloque(self):
        errores = generar.generar(self.tmp)
        self.assertEqual(errores, [])
        indice = (self.tmp / "noticias" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Noticias de avicultura", indice)
        self.assertIn("Cada día, la actualidad avícola", indice)
        self.assertIn("La redacción está en marcha", indice)
        self.assertIn('<link rel="canonical" href="https://granjarentable.com/noticias/">', indice)
        self.assertIn('data-nav="noticias" aria-current="page"', indice)
        portada = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Noticias de hoy", portada)
        self.assertIn('href="noticias/"', portada)
        self.assertIn('data-nav="noticias"', portada)
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual(sitemap.count("https://granjarentable.com/noticias/"), 1)

    def test_tarjeta_con_variante_conserva_tamano_y_titulo_accesible(self):
        noticia(self.tmp, "2026-12-19-pienso-sube.md")
        noticias, errores = generar.cargar_noticias(self.tmp, incluir_borradores=False)
        self.assertEqual(errores, [])
        ficha, = noticias
        ficha["imagen_800"] = "img/blog/noticia-pienso-sube-800.webp"
        tarjeta = generar.tarjeta_noticia(ficha, "../", sizes=generar.SIZES_CATEGORIA)
        self.assertIn(f'sizes="{generar.SIZES_CATEGORIA}"', tarjeta)
        self.assertIn('srcset="../img/blog/noticia-pienso-sube-800.webp 800w, ', tarjeta)
        self.assertIn(f'aria-label="{ficha["titulo"]}"><img', tarjeta)
        self.assertIn('loading="lazy"', tarjeta)
        indice = generar.pagina_noticias([dict(ficha, publicar=False), ficha, ficha])
        self.assertEqual(indice.count('loading="eager"'), 1)
        primera, segunda = indice.split('class="pcard-media post-media"')[1:]
        self.assertIn('loading="eager"', primera)
        self.assertIn('loading="lazy"', segunda)
        self.assertIn(f'Leer la noticia<span class="sr"> «{ficha["titulo"]}»</span>', tarjeta)
        self.assertIn(f'sizes="{generar.SIZES_ARTICULO}"', generar.tarjeta_noticia(ficha, "../"))

    def test_h1_de_noticia_conserva_titulo_y_tarjetas(self):
        noticia(self.tmp, "2026-12-19-incubacion.md", titulo="Datos de incubación",
                titulo_seo="Incubación en España", h1="Datos de incubación en España")
        self.assertEqual(generar.generar(self.tmp), [])
        html = (self.tmp / "noticias/incubacion.html").read_text(encoding="utf-8")
        self.assertIn("<title>Incubación en España | Granja Rentable</title>", html)
        self.assertIn("<h1>Datos de incubación en España</h1>", html)
        self.assertIn('"headline":"Datos de incubación en España"', html)
        self.assertEqual(html.count("Datos de incubación en España"), 2)
        for ruta in ("index.html", "noticias/index.html"):
            indice = (self.tmp / ruta).read_text(encoding="utf-8")
            self.assertIn("Datos de incubación", indice)
            self.assertNotIn("Datos de incubación en España", indice)

    def test_publicada_sale_en_indice_portada_y_sitemap_y_el_borrador_no(self):
        noticia(self.tmp, "2026-12-19-pienso-sube.md")
        noticia(self.tmp, "2026-12-19-borrador-oculto.md", borrador="true",
                titulo="Una noticia todavía en borrador",
                imagen="img/blog/noticia-borrador.webp", imagen_og="img/blog/noticia-borrador-og.webp")
        errores = generar.generar(self.tmp)
        self.assertEqual(errores, [])
        pagina = self.tmp / "noticias" / "pienso-sube.html"
        self.assertTrue(pagina.is_file())
        html = pagina.read_text(encoding="utf-8")
        self.assertIn("El pienso de ponedoras sube esta semana", html)
        self.assertIn('"@type":"NewsArticle"', html)
        self.assertIn("Boletín de precios de prueba", html)
        self.assertFalse((self.tmp / "noticias" / "borrador-oculto.html").exists())
        indice = (self.tmp / "noticias" / "index.html").read_text(encoding="utf-8")
        destino = 'href="/noticias/pienso-sube.html"'
        titulo = "El pienso de ponedoras sube esta semana"
        self.assertIn(f'{destino} aria-label="{titulo}"><img', indice)
        self.assertIn(f'{destino}>Leer la noticia<span class="sr"> «{titulo}»</span>', indice)
        self.assertIn("19 de diciembre de 2026", indice)
        self.assertNotIn("borrador-oculto", indice)
        portada = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertIn("Noticias de hoy", portada)
        self.assertIn('href="noticias/pienso-sube.html"', portada)
        self.assertIn("El pienso de ponedoras sube esta semana", portada)
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://granjarentable.com/noticias/pienso-sube.html", sitemap)
        self.assertNotIn("borrador-oculto", sitemap)

    def test_al_borrar_el_markdown_la_pagina_desaparece(self):
        noticia(self.tmp, "2026-12-19-pienso-sube.md")
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertTrue((self.tmp / "noticias" / "pienso-sube.html").is_file())
        (self.tmp / "_noticias" / "2026-12-19-pienso-sube.md").unlink()
        self.assertEqual(generar.generar(self.tmp), [])
        self.assertFalse((self.tmp / "noticias" / "pienso-sube.html").exists())
        sitemap = (self.tmp / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("pienso-sube", sitemap)
        self.assertEqual(sitemap.count("https://granjarentable.com/noticias/"), 1)
        portada = (self.tmp / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("pienso-sube", portada)
        self.assertIn("Ver las noticias", portada)

    def test_sin_imagen_no_se_publica(self):
        noticia(self.tmp, "2026-12-19-pienso-sube.md", imagen="", imagen_og="")
        errores = generar.generar(self.tmp)
        self.assertTrue(errores)
        self.assertIn("sin imagen no se publica", " ".join(errores))


if __name__ == "__main__":
    unittest.main()
