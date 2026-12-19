from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from enlaces_editoriales import comprobar


class Enlaces(unittest.TestCase):
    def analizar(self, inicio):
        with TemporaryDirectory() as carpeta, redirect_stdout(StringIO()):
            sitio = Path(carpeta)
            (sitio / "blog").mkdir()
            (sitio / "blog/index.html").write_text(inicio, encoding="utf-8")
            (sitio / "index.html").write_text('<h1 id="año"></h1><a name="historia"></a>', encoding="utf-8")
            return comprobar(sitio)

    def test_fragmentos_relativos_absolutos_y_consultas(self):
        self.assertFalse(self.analizar('''
          <a href="/?x=3#a%C3%B1o"></a><a href="../#historia"></a>
          <a href="https://granjarentable.com/blog/#uno"></a><p id="uno"></p>
          <a href="//externo.test/sin-pagina"></a><a href="mailto:test@example.org"></a>
          <a href="#uno:~:text=prueba"></a>'''))

    def test_detecta_imagen_ancla_duplicado_y_archivos(self):
        errores = self.analizar('''
          <img src="../foto.webp?v=2"><a href="../#falta"></a>
          <p id="a"></p><span id="a"></span><link rel="stylesheet" href="b.css">
          <script src="/c.js"></script><a href="/%2E%2E/archivo"></a>''')
        self.assertEqual(len(errores), 6)
        self.assertIn("Sin ancla /#falta", errores)
        self.assertEqual(errores["ID duplicado #a"], {"blog/index.html"})

    def test_rechaza_salida_vacia(self):
        with TemporaryDirectory() as carpeta, self.assertRaises(ValueError):
            comprobar(Path(carpeta))


if __name__ == "__main__":
    unittest.main()
