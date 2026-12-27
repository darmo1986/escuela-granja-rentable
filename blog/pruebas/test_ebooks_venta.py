#!/usr/bin/env python3
"""Siete ebooks activos a 3,00 USD con consentimiento individual y Premium separado."""
import re
from html import unescape
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PAGINA = RAIZ / "ebooks" / "index.html"
MENU = RAIZ / "blog" / "plantillas" / "menu.html"


class EbooksVenta(unittest.TestCase):
    def setUp(self):
        html = PAGINA.read_text(encoding="utf-8")
        self.html = re.sub(r"<!--.*?-->", "", html.split("<script>", 1)[0], flags=re.S)
        self.menu = MENU.read_text(encoding="utf-8")

    def test_disponibilidad_del_selector(self):
        selector = self.html.split('<section class="ebook-selector"', 1)[1].split('</section>', 1)[0]
        self.assertIn('Siete guías en PDF, todas disponibles.', selector)
        enlaces = re.findall(r'<a href="#([^"]+)"', selector)
        compra = set(re.findall(r'data-stripe-ebook="([^"]+)"', self.html))
        muestras = set(re.findall(r'data-muestra-ebook="([^"]+)"', self.html))
        proximas = {clave for clave, ficha in re.findall(
            r'<section class="ebook-venta" id="([^"]+)">(.*?)</section>', self.html, re.S)
            if 'class="ebook-proximamente" disabled' in ficha}
        self.assertEqual(len(enlaces), 7)
        self.assertEqual(len(compra), 7)
        self.assertEqual(muestras, compra)
        self.assertEqual(len(proximas), 0)
        self.assertTrue(compra.isdisjoint(proximas))
        self.assertCountEqual(enlaces, compra | proximas)

    def test_siete_ebooks_a_tres_y_premium_a_29(self):
        self.assertIn("Cada ebook disponible cuesta 3,00 USD.", self.html)
        self.assertIn('href="../premium.html"', self.html)
        self.assertIn("Pago único por un mes desde la confirmación del pago, sin renovación automática.", self.html)
        self.assertIn("Precio total por un mes.", self.html)
        self.assertNotIn("29 € al mes", self.html)
        self.assertNotIn("Al mes. El curso", self.html)
        self.assertNotIn("No hay portada", self.html)
        self.assertNotIn("guia-avicultura", self.html)
        self.assertNotIn("dado de alta", self.html)
        self.assertNotIn("Apps Script", self.html)
        self.assertNotIn("Próximamente. Todavía no está a la venta.", self.html)
        self.assertNotIn("Honey Trading", self.html)
        self.assertNotIn("Los cuatro", self.html)
        self.assertNotIn("los cuatro", self.html)
        self.assertEqual(len(re.findall(r'<p class="precio">3,00 USD</p>', self.html)), 7)
        self.assertEqual(len(re.findall(r"<strong>3,00 USD</strong>", self.html)), 7)
        self.assertEqual(len(re.findall(r'<p class="precio">29 €</p>', self.html)), 1)
        self.assertNotIn("2,00 USD", self.html)
        self.assertNotIn("5,00 USD", self.html)
        resto = self.html.replace("29 €", "").replace("en euros", "")
        self.assertNotIn("€", resto)

    def test_espana_no_cambia_la_moneda(self):
        self.assertIn("Si eliges España, el importe sigue en USD", self.html)
        self.assertIn("Este importe no pasa a euros.", self.html)
        self.assertIn("tipo general del IGIC (7 %)", self.html)

    def test_consentimiento_visible_y_sin_marcar(self):
        self.assertEqual(len(re.findall(r"<fieldset class=\"ebook-consent\">", self.html)), 7)
        self.assertEqual(len(re.findall(r'data-ebook-check="[^"]+"', self.html)), 7)
        self.assertIsNone(re.search(r'data-ebook-check="[^"]+"[^>]*\schecked', self.html))
        self.assertIn(
            "Solicito que el contenido digital se entregue inmediatamente y reconozco que perderé mi derecho de desistimiento cuando comience la descarga.",
            self.html,
        )
        self.assertEqual(self.html.count("condiciones de venta"), 7)

    def test_cada_ebook_tiene_su_clave_y_consentimiento(self):
        claves = re.findall(r'data-stripe-ebook="([^"]+)"', self.html)
        self.assertEqual(claves, ["pienso-hacer", "pienso-elegir", "guia-empezar", "alimenta-ponedoras",
                                  "gallinaza-compostaje", "libro-seguimiento-granja", "enfermedades-gallinas"])
        self.assertEqual(re.findall(r'data-ebook-check="([^"]+)"', self.html), claves)
        self.assertNotIn('data-stripe-ebook="gallinas"', self.html)
        self.assertNotIn("Gallinas —", self.html)

    def test_portadas_de_ia_esperan_la_foto_envato(self):
        esperadas = {
            "pienso-hacer": "Cómo hacer tu propio pienso",
            "pienso-elegir": "Cómo elegir el pienso",
            "guia-empezar": "Guía para empezar tu granja",
            "alimenta-ponedoras": "Alimenta bien a tus ponedoras",
        }
        self.assertEqual(self.html.count("Foto: Envato Elements"), 5)
        fotos = {
            "pienso-hacer": "Granjero echando avena en el comedero",
            "pienso-elegir": "Gallina en el comedero",
            "guia-empezar": "Gallinero rojo con gallinas",
            "alimenta-ponedoras": "Gallina en el nido con huevos",
        }
        for clave, titulo in esperadas.items():
            self.assertIn(f'id="{clave}"', self.html)
            self.assertIn(f'src="../img/portadas-envato/{clave}.webp"', self.html)
            self.assertIn(f'alt="{fotos[clave]}"', self.html)
            self.assertIn('width="1200"', self.html)
            self.assertIn(
                f'class="ebook-portada-titulo" aria-hidden="true">{titulo}</span>',
                self.html,
            )
            self.assertIn(f'data-stripe-ebook="{clave}"', self.html)
        self.assertNotIn("data-stripe-ebook=\"grillos\"", self.html)
        self.assertNotIn("data-stripe-ebook=\"mosca-soldado\"", self.html)
        self.assertNotIn("data-stripe-ebook=\"gusanos\"", self.html)
        self.assertNotIn("data-stripe-ebook=\"plantas-proteicas\"", self.html)
        for foto in (
            "../img/ebook-gallinaza-compostaje-480.webp",
            "../img/ebook-libro-seguimiento-granja-480.webp",
            "../img/ebook-enfermedades-gallinas-480.webp",
        ):
            self.assertIn(foto, self.html)
        self.assertNotIn("portadas-envato/gallinaza", self.html)
        self.assertNotIn("portadas-envato/libro-seguimiento", self.html)
        self.assertNotIn("portadas-envato/enfermedades", self.html)

    def test_ebooks_entra_en_el_menu_visible(self):
        enlace = re.search(r'<a[^>]*data-nav="ebooks"[^>]*>', self.menu)
        self.assertIsNotNone(enlace)
        self.assertNotIn("nav-extra", enlace.group(0))
        self.assertIn('href="/ebooks/"', enlace.group(0))

    def test_proteina_cuatro_fichas_ocultas_sin_venta(self):
        # 18-dic-2026: los manuales de proteína existen, pero su pago no está
        # activado; las fichas quedan comentadas en el HTML (fuera de la vista)
        # y no se anuncian como «Próximamente» ni en PreOrder.
        import json
        for clave in ("grillos", "mosca-soldado", "gusanos", "plantas-proteicas"):
            self.assertNotIn(f'id="{clave}"', self.html)
            self.assertNotIn(f'href="#{clave}"', self.html)
        self.assertEqual(self.html.count("Próximamente</button>"), 0)
        self.assertNotIn("Próximamente", self.html)
        bruto = PAGINA.read_text(encoding="utf-8")
        for clave in ("grillos", "mosca-soldado", "gusanos", "plantas-proteicas"):
            self.assertIn(f'id="{clave}"', bruto)  # la ficha sigue en el archivo, comentada
        bloques = re.findall(r'<script type="application/ld[+]json">(.*?)</script>', bruto, re.S)
        self.assertEqual(len(bloques), 1)
        datos = json.loads(bloques[0])
        self.assertEqual(datos["@type"], "CollectionPage")
        self.assertNotRegex(bloques[0], r'"@type"\s*:\s*"(?:Product|Offer)"')
        lista = datos["mainEntity"]
        self.assertEqual(lista["@type"], "ItemList")
        elementos = lista["itemListElement"]
        self.assertEqual(lista["numberOfItems"], 7)
        self.assertEqual(len(elementos), 7)
        visibles = re.findall(
            r'<section class="ebook-venta" id="([^"]+)">.*?<h2[^>]*>(.*?)</h2>',
            self.html, re.S,
        )
        self.assertEqual(
            [(n["url"], n["name"]) for n in elementos],
            [("https://granjarentable.com/ebooks/#" + slug, unescape(titulo))
             for slug, titulo in visibles],
        )
        self.assertEqual([n["@type"] for n in elementos], ["ListItem"] * 7)
        self.assertEqual([n["position"] for n in elementos], list(range(1, 8)))


if __name__ == "__main__":
    unittest.main()
