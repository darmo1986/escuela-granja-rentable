import json
import re
import unittest
from pathlib import Path

from diferir_listado import INICIALES, TARJETA, empaquetar

TIENDA = Path(__file__).resolve().parents[2] / "tienda"


class Listado(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (TIENDA / "index.html").read_text(encoding="utf-8")
        cls.catalogo = json.loads((TIENDA / "catalogo.json").read_text(encoding="utf-8"))

    def test_conserva_tarjetas_y_metadatos(self):
        portada, archivo, datos = empaquetar(self.html, self.catalogo)
        self.assertIn(f'data-t-listado="/tienda/{archivo}"', portada)
        self.assertIn(f'data-t-total="{len(self.catalogo)}"', portada)
        iniciales = TARJETA.findall(portada)
        diferidas = [tarjeta for grupo in json.loads(datos).values() for tarjeta in TARJETA.findall(grupo)]
        self.assertEqual(len(iniciales), INICIALES)
        self.assertEqual(iniciales + diferidas, TARJETA.findall(self.html))
        patron = r'(<link rel="canonical"[^>]+>|<script type="application/ld\+json">[^<]+</script>)'
        self.assertEqual(re.findall(patron, portada), re.findall(patron, self.html))
        for categoria in {p["categoria_slug"] for p in self.catalogo}:
            self.assertIn(f'href="/tienda/c/{categoria}/"', portada)
            self.assertTrue((TIENDA / "c" / categoria / "index.html").is_file())
        self.assertLess(len(portada), len(self.html))

    def test_rechaza_inventario_incompleto(self):
        with self.assertRaisesRegex(ValueError, "no coincide"):
            empaquetar(self.html, self.catalogo[:-1])

    def test_rechaza_ficha_duplicada_en_portada(self):
        tarjeta = TARJETA.findall(self.html)[-1]
        anterior = TARJETA.findall(self.html)[-2]
        with self.assertRaisesRegex(ValueError, "todas las fichas"):
            empaquetar(self.html.replace(tarjeta, anterior, 1), self.catalogo)

    def test_rechaza_resenas_heredadas_en_fragmento(self):
        patron = re.compile(r'https://www\.amazon\.com/dp/[A-Za-z0-9]+[^"]*')
        tarjeta = next(t for t in TARJETA.findall(self.html)[INICIALES:] if patron.search(t))
        anterior = patron.search(tarjeta)
        destino = anterior.group().replace('/dp/', '/product-reviews/')
        with self.assertRaisesRegex(ValueError, "reseñas"):
            empaquetar(self.html.replace(tarjeta, tarjeta.replace(anterior.group(), destino, 1), 1), self.catalogo)


if __name__ == "__main__":
    unittest.main()
