import json
import re
import unittest
from pathlib import Path

from listas_por_uso import LISTAS, SUBIR_A_LISTAS, bloque_listas_por_uso

RAIZ = Path(__file__).resolve().parents[2]


class ListasPorUso(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogo = json.loads((RAIZ / "tienda/catalogo.json").read_text(encoding="utf-8"))
        cls.html = (RAIZ / "tienda/index.html").read_text(encoding="utf-8")

    def test_portada_en_sincronia_y_fichas_reales(self):
        bloque = bloque_listas_por_uso(self.catalogo, "../")
        self.assertEqual(self.html.count(bloque), 1)
        self.assertEqual(self.html.count(SUBIR_A_LISTAS), 1)
        self.assertEqual(self.html.count('id="amazon"'), 1)
        self.assertTrue((RAIZ / "contacto.html").is_file())
        self.assertEqual(re.findall(r"<h3>(.*?)</h3>", bloque),
                         ["Primer gallinero", "Incubar en casa", "Codornices"])
        slugs = re.findall(r'href="\.\./tienda/p/([^/]+)/"', bloque)
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(len(slugs), sum(len(items) for _, _, items in LISTAS))
        self.assertEqual(bloque.count("<strong>Elige si:</strong>"), len(slugs))
        self.assertEqual(bloque.count("<strong>Descarta si:</strong>"), len(slugs))
        for slug in slugs:
            pagina = RAIZ / f"tienda/p/{slug}/index.html"
            self.assertTrue(pagina.is_file(), slug)
            self.assertIn(f'<link rel="canonical" href="https://granjarentable.com/tienda/p/{slug}/">',
                          pagina.read_text(encoding="utf-8"))
        self.assertNotRegex(bloque, r'https?://|data-t-(card|bloque)')

    def test_avisa_si_una_referencia_deja_de_estar_activa(self):
        retirado = LISTAS[0][2][0][0]
        with self.assertRaisesRegex(ValueError, retirado):
            bloque_listas_por_uso([p for p in self.catalogo if p["asin"] != retirado], "../")


if __name__ == "__main__":
    unittest.main()
