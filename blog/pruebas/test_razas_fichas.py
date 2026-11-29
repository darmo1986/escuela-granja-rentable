"""Fichas de raza: fotos que existen, guía según la aptitud y catálogo sin datos inventados."""
import json
import re
import unittest
from pathlib import Path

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

    def test_tabla_y_filtro_espanol_usan_las_fichas(self):
        html = (ROOT / "razas.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('<th scope="row">'), 47)
        self.assertIn("Razas españolas y autóctonas", html)
        self.assertIn(">Euskal Oiloa</a></h3>\n<p class=\"raza-etiqueta\">", html)
        self.assertNotIn(">Cubalaya</a></h3>\n<p class=\"raza-etiqueta\">", html)
        self.assertNotIn(">Araucana</a></h3>\n<p class=\"raza-etiqueta\">", html)
        datos = json.loads((ROOT / "js/test-razas-datos.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))
        self.assertEqual(len(datos), 47)

    def test_como_mucho_dos_banners_y_youtube_solo_con_video(self):
        for ruta in (ROOT / "razas").glob("*.html"):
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

    def test_la_barra_movil_cabe_en_una_fila(self):
        css = (ROOT / "css/inicio.css").read_text(encoding="utf-8")
        self.assertIn("flex-wrap:nowrap", css)
        self.assertIn("max-width:430px", css)


if __name__ == "__main__":
    unittest.main()
