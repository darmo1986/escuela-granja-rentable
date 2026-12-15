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
        self.assertRegex(html, r'data-inicio-curso[^>]*>[^<]*gratis')
        self.assertIn("pago único de 29 € por un mes desde la confirmación del pago, sin renovación automática", html)
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", (ROOT / "ebooks/index.html").read_text(encoding="utf-8"))
        self.assertLess(html.find("Hazte miembro"), html.find('class="gr-shortcuts"') + 5000)
        self.assertIn("2,99 €", html)
        self.assertIn("El alta y la baja se hacen en YouTube", html)

    def test_ebooks_siguen_a_tres_dolares(self):
        html = (ROOT / "ebooks/index.html").read_text(encoding="utf-8")
        # Excluir la ficha Gallinas archivada en un comentario; las 11 visibles son 7 activas y 4 próximas.
        visible = re.sub(r"<!--.*?-->", "", html, flags=re.S)
        ids = (
            "pienso-hacer", "pienso-elegir", "guia-empezar", "alimenta-ponedoras",
            "gallinaza-compostaje", "libro-seguimiento-granja", "enfermedades-gallinas",
            "grillos", "mosca-soldado", "gusanos", "plantas-proteicas",
        )
        self.assertEqual(len(re.findall(r'<p class="precio">3,00 USD</p>', visible)), len(ids))
        self.assertIn("Cada ebook disponible cuesta 3,00 USD.", visible)
        self.assertIn("La tarjeta sigue cobrando 3,00 USD.", visible)
        self.assertIn("Pago único por un mes desde la confirmación del pago, sin renovación automática.", visible)
        self.assertNotIn("29 € al mes", visible)
        self.assertEqual(visible.count('<p class="precio">29 €</p>'), 1)
        for slug in ids:
            section = re.search(r'<section\b[^>]*id="' + slug + r'"[^>]*>(.*?)</section>', visible, re.S)
            self.assertIsNotNone(section, slug)
            self.assertEqual(section.group(1).count('<p class="precio">3,00 USD</p>'), 1, slug)
        self.assertEqual(re.findall(r'data-stripe-ebook="([^"]+)"', visible.split("<script>", 1)[0]), list(ids[:7]))
        self.assertEqual(re.findall(r'data-ebook-check="([^"]+)"', visible.split("<script>", 1)[0]), list(ids[:7]))
        for slug in ids[7:]:
            section = re.search(r'<section\b[^>]*id="' + slug + r'"[^>]*>(.*?)</section>', visible, re.S)
            self.assertIn("Próximamente</button>", section.group(1), slug)
        scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', visible, re.S)
        self.assertEqual(len(scripts), 1)
        productos = [entry for script in scripts for entry in json.loads(script).get("@graph", [])
                     if entry.get("@type") == "Product"]
        urls = ["https://granjarentable.com/ebooks/#" + slug for slug in ids]
        listas = [entry for script in scripts for entry in json.loads(script).get("@graph", [])
                  if entry.get("@type") in ("ItemList", "CollectionPage")]
        if productos:
            self.assertFalse(listas, "No mezclar dos catálogos estructurados")
            self.assertEqual([o["offers"]["url"] for o in productos], urls)
            self.assertTrue(all(o["offers"]["price"] == "3.00" and o["offers"]["priceCurrency"] == "USD"
                                for o in productos))
        else:
            def revisar(nodo):
                if isinstance(nodo, list):
                    return [i for item in nodo for i in revisar(item)]
                if not isinstance(nodo, dict):
                    return []
                if nodo.get("@type") == "ItemList":
                    return [nodo]
                return revisar(list(nodo.values()))
            catalogos = revisar([json.loads(script) for script in scripts])
            self.assertEqual(len(catalogos), 1)
            self.assertEqual(catalogos[0]["numberOfItems"], len(ids))
            self.assertEqual([i["url"] for i in catalogos[0]["itemListElement"]], urls)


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
