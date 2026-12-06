"""Ronda de ventas: textos, barra, prueba social real y schema, sin tocar precios."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class VentasNivel(unittest.TestCase):
    def test_portada_prueba_social_y_barra(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("47,4 mil suscriptores y 353 vídeos", html)
        self.assertIn("29 de noviembre de 2026", html)
        self.assertIn("https://www.youtube.com/@GranjaRentable", html)
        self.assertIn("No es una opinión de compradores.", html)
        self.assertNotRegex(html, r"\d+\s+clientes satisfechos")
        self.assertIn('class="gr-barra"', html)
        self.assertIn("No hay cuota ni renovación.", html)
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", (ROOT / "ebooks/index.html").read_text(encoding="utf-8"))
        self.assertLess(html.find("Hazte miembro"), html.find('class="gr-shortcuts"') + 5000)
    def test_membresias_confirman_precios_por_plataforma(self):
        for ruta in ("index.html", "curso.html", "youtube/index.html", "tienda/merchandising/index.html"):
            with self.subTest(ruta=ruta):
                html = (ROOT / ruta).read_text(encoding="utf-8")
                self.assertNotIn("2,99 €", html)
                self.assertIn('href="https://www.youtube.com/@GranjaRentable/join">Unirme en YouTube</a>', html)
                self.assertIn('href="https://www.facebook.com/GranjaRentable">Ver Granja Rentable en Facebook</a>', html)
                self.assertIn("Consulta el precio mensual antes de confirmar.", html)
                self.assertIn("El alta y la baja se gestionan en la plataforma que elijas.", html)

    def test_membresia_no_condiciona_el_curso_gratuito(self):
        html = (ROOT / "curso.html").read_text(encoding="utf-8")
        self.assertIn("El curso sigue siendo gratuito; la membresía es opcional.", html)
        self.assertIn('id="continuar"', html)

    def test_ebooks_siguen_a_tres_dolares(self):
        html = (ROOT / "ebooks/index.html").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r'<p class="precio">3,00 USD</p>', html)), 5)
        self.assertIn(
            "Cada ebook disponible cuesta 3,00 USD. Y si quieres ayuda personal, el asesoramiento Premium cuesta 29 € al mes.",
            html,
        )
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", html)
        bloque = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@graph":\[\{"@type":"Product".*?})</script>', html)
        self.assertIsNotNone(bloque)
        datos = json.loads(bloque.group(1))
        ofertas = [n for n in datos["@graph"] if n["@type"] == "Product"]
        self.assertEqual(len(ofertas), 4)
        self.assertTrue(all(o["offers"]["price"] == "3.00" and o["offers"]["priceCurrency"] == "USD" for o in ofertas))

    def test_curso_abre_el_boton_antes_del_banner(self):
        html = (ROOT / "curso.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('id="continuar"'), 1)
        self.assertLess(html.find('id="continuar"'), html.find("data-anuncios-arriba"))
        self.assertIn("no hay cuota ni renovación", html)
        for slug in ("l01.html", "l02.html", "l03.html", "l04a.html", "l04b.html"):
            self.assertIn(f"https://granjarentable.com/lecciones/{slug}", html)

    def test_l03_no_cobra_la_maquina(self):
        html = (ROOT / "lecciones/l03.html").read_text(encoding="utf-8")
        self.assertIn("Esta web no cobra la máquina", html)
        self.assertIn("B0793HHZ1L", html)
        self.assertIn("amazon.com", html)
        self.assertNotIn("amazon.com.mx", html)
        self.assertNotIn("amazon.es", html)

    def test_imagen_de_raza_reserva_espacio(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('src="img/razas/australorp.webp" alt="Gallina Australorp negra" width="1600" height="1067" loading="lazy"', html)

    def test_anuncios_y_endpoint_intactos(self):
        cfg = (ROOT / "js/config.js").read_text(encoding="utf-8")
        self.assertIn("activo: false", cfg)
        self.assertIn("adsterraPilot: false", cfg)
        self.assertIn(
            "https://script.google.com/macros/s/AKfycbyeSZCE95DI1wdls0MiNoKdh92i8ve0GkkJHy4GAY3p4pWsBCRhs0hb3bmUMTV-Xw0Wzw/exec",
            cfg,
        )


if __name__ == "__main__":
    unittest.main()
