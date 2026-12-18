"""Ronda de ventas: textos, barra, prueba social real y schema, sin tocar precios.

Actualizado el 15 de diciembre de 2026 para reflejar la web publicada: once ebooks
a 3,00 USD (siete a la venta y cuatro de proteína en «Próximamente»), el texto
actual del hero de la portada y el orden actual de la cabecera del curso.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

ACTIVOS = (
    "pienso-hacer", "pienso-elegir", "guia-empezar", "alimenta-ponedoras",
    "gallinaza-compostaje", "libro-seguimiento-granja", "enfermedades-gallinas",
)
PROXIMOS = ("grillos", "mosca-soldado", "gusanos", "plantas-proteicas")


def sin_comentarios(html):
    return re.sub(r"<!--.*?-->", "", html, flags=re.S)


class VentasNivel(unittest.TestCase):
    def test_portada_prueba_social_y_barra(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("47,4 mil suscriptores y 353 vídeos", html)
        self.assertIn("29 de noviembre de 2026", html)
        self.assertIn("https://www.youtube.com/@GranjaRentable", html)
        self.assertIn("No es una opinión de compradores.", html)
        self.assertNotRegex(html, r"\d+\s+clientes satisfechos")
        self.assertIn('class="gr-barra"', html)
        # El 2 de diciembre de 2026 (7168524c) cambió el texto del hero de la portada.
        # Hoy dice que el curso es gratis, y la descripción lo repite.
        self.assertIn("Curso gratis de 5 lecciones en vídeo.", html)
        self.assertIn("curso gratis de 5 lecciones", html)
        self.assertNotIn("cuota mensual", html)
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", (ROOT / "ebooks/index.html").read_text(encoding="utf-8"))
        self.assertLess(html.find("Hazte miembro"), html.find('class="gr-shortcuts"') + 5000)
        self.assertIn("2,99 €", html)
        self.assertIn("El alta y la baja se hacen en YouTube", html)

    def test_accesos_de_portada_en_el_flujo_de_lectura(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('class="gr-barra"'), 1)
        barra = html.index('class="gr-barra"')
        self.assertLess(html.index('class="gr-shortcuts"'), barra)
        self.assertLess(barra, html.index('</main>'))
        enlaces = re.findall(r'href="([^"]+)"', html[barra:html.index('</nav>', barra)])
        self.assertEqual(enlaces, ['curso.html', 'ebooks/', 'https://www.youtube.com/@GranjaRentable/join'])
        css = (ROOT / "css/inicio.css").read_text(encoding="utf-8")
        for regla in re.findall(r'\.gr-barra\s*\{([^}]*)\}', css):
            self.assertNotRegex(regla, r'position:\s*(fixed|sticky|absolute)')

    def test_ebooks_siguen_a_tres_dolares(self):
        html = (ROOT / "ebooks/index.html").read_text(encoding="utf-8")
        # Once ebooks visibles a 3,00 USD: siete a la venta y cuatro de proteína
        # en «Próximamente». La ficha «Gallinas» está comentada y no cuenta.
        visible = sin_comentarios(html)
        self.assertEqual(len(re.findall(r'<p class="precio">3,00 USD</p>', visible)), 11)
        secciones = {
            re.search(r'id="([^"]+)"', cabecera).group(1): cuerpo
            for cabecera, cuerpo in re.findall(
                r'(<section[^>]*class="ebook-venta[^"]*"[^>]*>)(.*?)</section>', visible, re.S)
        }
        for slug in ACTIVOS:
            self.assertIn(f'data-stripe-ebook="{slug}"', secciones[slug])
            self.assertIn('<p class="precio">3,00 USD</p>', secciones[slug])
        for slug in PROXIMOS:
            self.assertIn("Próximamente", secciones[slug])
            self.assertNotIn("data-stripe-ebook", secciones[slug])
            self.assertIn('<p class="precio">3,00 USD</p>', secciones[slug])
        self.assertNotIn("gallinas", secciones)
        self.assertIn('<p class="precio">29 €</p>', secciones["asesoramiento"])
        self.assertIn("sin renovación automática", secciones["asesoramiento"])
        self.assertIn("Precio total por un mes.", secciones["asesoramiento"])
        self.assertNotIn("Al mes.", secciones["asesoramiento"])
        self.assertNotIn("29 € al mes", visible)
        self.assertIn(
            "Cada ebook disponible cuesta 3,00 USD.",
            html,
        )
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", html)
        bloque = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@graph":\[\{"@type":"Product".*?})</script>', html)
        self.assertIsNotNone(bloque)
        datos = json.loads(bloque.group(1))
        ofertas = [n for n in datos["@graph"] if n["@type"] == "Product"]
        self.assertEqual(len(ofertas), 11)
        self.assertTrue(all(o["offers"]["price"] == "3.00" and o["offers"]["priceCurrency"] == "USD" for o in ofertas))
        disponibilidad = {o["url"].rsplit("#", 1)[1]: o["offers"]["availability"] for o in ofertas}
        self.assertEqual(
            sorted(k for k, v in disponibilidad.items() if v == "https://schema.org/InStock"), sorted(ACTIVOS))
        self.assertEqual(
            sorted(k for k, v in disponibilidad.items() if v == "https://schema.org/PreOrder"), sorted(PROXIMOS))

    def test_curso_abre_el_boton_antes_del_banner(self):
        html = (ROOT / "curso.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('id="continuar"'), 1)
        # Desde el 2 de diciembre de 2026 el banner de ebook va encima del botón
        # «Empezar el curso gratis». Se comprueba que siguen los dos, una sola vez,
        # dentro de la cabecera del curso y antes del temario.
        self.assertEqual(html.count("data-anuncios-arriba"), 1)
        cabecera = re.search(r'<section class="page-hero gr-course-intro">(.*?)</section>', html, re.S)
        self.assertIsNotNone(cabecera)
        self.assertIn('id="continuar"', cabecera.group(1))
        self.assertIn("data-anuncios-arriba", cabecera.group(1))
        self.assertLess(html.find('id="continuar"'), html.find('id="temario-publicado"'))
        self.assertIn("no hay cuota ni renovación", html)
        for slug in ("l01.html", "l02.html", "l03.html", "l04a.html", "l04b.html"):
            self.assertIn(f"https://granjarentable.com/lecciones/{slug}", html)

    def test_l03_no_cobra_la_maquina(self):
        html = (ROOT / "lecciones/l03.html").read_text(encoding="utf-8")
        self.assertIn("Esta web no cobra la máquina", html)
        self.assertNotIn("B0793HHZ1L", html)
        self.assertNotRegex(html, r'href="[^"]*amazon\.com')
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
