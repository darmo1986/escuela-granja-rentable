"""Comprueba la salida pública, incluidas las fichas que se editan a mano."""
import json
from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parents[2]
ZONA = RAIZ / "enfermedades"
DATOS = json.loads((RAIZ / "_fuentes/enfermedades/articulos.json").read_text(encoding="utf-8"))
PORTADA = (RAIZ / "enfermedades.html").read_text(encoding="utf-8")


class Enfermedades(unittest.TestCase):
    def test_sin_marcadores_de_imagen(self):
        for ruta in ZONA.rglob("*.html"):
            with self.subTest(pagina=ruta.name):
                self.assertNotRegex(ruta.read_text(encoding="utf-8"),
                                    r'enf-ph|Texto alternativo:|La (?:imagen|foto) se publicará')

    def test_categorias_solo_con_fichas_publicadas(self):
        for cat in DATOS["categorias"]:
            nombre = cat["id"]
            fichas = [a["id"] for a in DATOS["articulos"]
                      if a["categoria"] == nombre and a["estado"] == "completo"]
            ruta = f"enfermedades/categoria/{nombre}.html"
            pagina = (RAIZ / ruta).read_text(encoding="utf-8")
            self.assertEqual(f'href="{ruta}"' in PORTADA, bool(fichas), nombre)
            self.assertCountEqual(re.findall(r'data-enf="([^"]+)"', pagina), fichas)
            for ficha in fichas:
                self.assertIn(f'href="../{ficha}.html"', pagina)
                self.assertIn("<h1>", (ZONA / f"{ficha}.html").read_text(encoding="utf-8"))

    def test_categoria_actual_en_menu_lateral(self):
        for ruta in ZONA.rglob("*.html"):
            pagina = ruta.read_text(encoding="utf-8")
            menu = re.search(r'<ul class="enf-sub-lista">(.*?)</ul>', pagina, re.S)
            if not menu:
                continue
            with self.subTest(pagina=ruta):
                enlaces = re.findall(r'<a href="([^"]+)" aria-current="([^"]+)"', menu[1])
                if ruta.parent == ZONA / "categoria":
                    esperados = [(ruta.name, "page")] if f'href="{ruta.name}"' in menu[1] else []
                else:
                    categoria = re.search(r'<nav class="enf-migas".*?</nav>', pagina, re.S)
                    rutas = re.findall(r'href="(categoria/[^"]+)"', categoria[0]) if categoria else []
                    esperados = [(href, "location") for href in rutas]
                self.assertEqual(enlaces, esperados)

    def test_solo_categorias_con_contenido(self):
        for ruta in [RAIZ / "enfermedades.html", *ZONA.rglob("*.html")]:
            with self.subTest(pagina=ruta.name):
                self.assertNotIn('class="enf-sub-n">0<', ruta.read_text(encoding="utf-8"))
        self.assertNotIn("Las ocho categorías", PORTADA)
        for cat in DATOS["categorias"]:
            existe = any(a["estado"] == "completo" and a["categoria"] == cat["id"]
                         for a in DATOS["articulos"])
            self.assertEqual('data-cat="' + cat["id"] + '"' in PORTADA, existe)

    def test_fichas_con_fuente_y_sin_pautas(self):
        for nombre in ["coccidiosis", "coriza", "acaro-rojo"]:
            pagina = (ZONA / (nombre + ".html")).read_text(encoding="utf-8")
            self.assertIn('href="https://www.msdvetmanual.com/es/', pagina)
            self.assertNotRegex(pagina, r"Soluciones naturales|entre las 3 y las 6 semanas|una vez al mes")
        self.assertIn('data-oficial="1"', PORTADA)

    def test_piojos_en_ficha_publicada(self):
        self.assertIn('id="piojos"', (ZONA / "acaro-rojo.html").read_text(encoding="utf-8"))
        self.assertRegex(PORTADA, r'data-enf="acaro-rojo" [^>]+data-sintomas="[^"]*plumas[^"]*" [^>]*piojos')
        if not any(a["id"] == "lombrices" and a["estado"] == "completo" for a in DATOS["articulos"]):
            self.assertNotIn("lombrices", (ZONA / "categoria/parasitarias.html").read_text(encoding="utf-8"))

    def test_atajo_piojos_conserva_canonica_de_la_ficha(self):
        pagina = (ZONA / "piojos.html").read_text(encoding="utf-8")
        ficha = "https://granjarentable.com/enfermedades/acaro-rojo.html"
        self.assertIn(f'<link rel="canonical" href="{ficha}">', pagina)
        self.assertIn('name="robots" content="noindex,follow"', pagina)
        self.assertIn(f'content="0; url={ficha}#piojos"', pagina)
        self.assertIn(f'location.replace("{ficha}#piojos")', pagina)
        self.assertIn(f'<a href="{ficha}#piojos">', pagina)


if __name__ == "__main__":
    unittest.main()
