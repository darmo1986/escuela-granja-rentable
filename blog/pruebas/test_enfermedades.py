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

    def test_piojos_en_ficha_publicada(self):
        self.assertIn('id="piojos"', (ZONA / "acaro-rojo.html").read_text(encoding="utf-8"))
        self.assertRegex(PORTADA, r'data-enf="acaro-rojo" [^>]+data-sintomas="[^"]*plumas[^"]*" [^>]*piojos')
        if not any(a["id"] == "lombrices" and a["estado"] == "completo" for a in DATOS["articulos"]):
            self.assertNotIn("lombrices", (ZONA / "categoria/parasitarias.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
