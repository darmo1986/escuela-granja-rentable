"""Pruebas del bloque de fuentes del blog, sin red ni publicación."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from blog.generar import html_fuentes


class FuentesEditoriales(unittest.TestCase):
    def test_sin_fuentes_y_texto_simple(self):
        self.assertEqual(html_fuentes([]), "")
        self.assertEqual(html_fuentes(["Lección L03", "Notas & anexos"]),
                         '<p class="fuentes"><strong>Fuentes:</strong> Lección L03 Notas &amp; anexos</p>')

    def test_notas_que_se_presentan_solas(self):
        for tipo in ("primarias", "técnicas"):
            nota = f"Fuentes {tipo} enlazadas en el texto, consultadas el 13 de noviembre."
            html = html_fuentes([nota])
            self.assertEqual(html, '<p class="fuentes"><strong>Fuentes</strong>' + nota[7:] + '</p>')

    def test_lista_con_referencias_y_comentarios(self):
        html = html_fuentes([
            "[Autor (2007)](https://ejemplo.org/obra(1)?a=1&b=2): tabla 3.",
            "[Diez semillas](forraje-hidroponico-gallinas.html): guía.",
            "Nota de la redacción.",
        ])
        self.assertEqual(html.count("<li>"), 3)
        self.assertEqual(html.count("<a "), 2)
        self.assertIn('href="https://ejemplo.org/obra(1)?a=1&amp;b=2"', html)
        self.assertIn('rel="noopener nofollow" target="_blank">Autor (2007)</a>: tabla 3.', html)
        self.assertIn('<a href="forraje-hidroponico-gallinas.html">Diez semillas</a>: guía.', html)
        self.assertIn('<li>Nota de la redacción.</li>', html)
        self.assertNotIn("](", html)

    def test_no_interpreta_html_ni_destinos_ambiguos(self):
        html = html_fuentes(["[<em>dato</em>](https://ejemplo.org/) <br>",
                             "[a](javascript:alert(1))", "[b](//ejemplo.org)",
                             "[c](data:text/html,prueba)", "[d](https:///sin-host)"])
        self.assertEqual(html.count("<a "), 1)
        self.assertIn("&lt;em&gt;dato&lt;/em&gt;</a> &lt;br&gt;", html)
        self.assertNotIn("<em>", html)
        self.assertNotIn("<br>", html)


if __name__ == "__main__":
    unittest.main()
