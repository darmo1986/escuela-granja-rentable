#!/usr/bin/env python3
"""Comprueba que los componentes comunes no publican promoción comercial."""
import importlib.util
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "blog"))

def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo

generar = cargar("generar_componentes", ROOT / "blog" / "generar.py")
verificador = cargar("verificar_publicacion_componentes", ROOT / "blog" / "verificar_publicacion.py")
MENU = (ROOT / "blog" / "plantillas" / "menu.html").read_text(encoding="utf-8")
PIE = (ROOT / "blog" / "plantillas" / "pie-sitio.html").read_text(encoding="utf-8")


class ComponentesComunes(unittest.TestCase):
    def test_plantillas_sin_promocion_comercial(self):
        for plantilla in (MENU, PIE):
            self.assertNotRegex(plantilla, r"(?i)href=[\"'][^\"']*(?:afiliados|/ebooks|/tienda)")
            self.assertNotRegex(plantilla, r"(?i)>(?:Afiliados|Ebooks|Tienda|Condiciones de venta|Condiciones de afiliados)<")
        shell = (ROOT / "blog" / "plantillas" / "pagina.html").read_text(encoding="utf-8")
        self.assertNotIn("mailto:ventas@granjarentable.com", shell)
        self.assertNotIn("Condiciones de venta", shell)

    def test_generador_reemplaza_componentes_legados_y_preserva_el_cuerpo(self):
        original = '''
<header><div class="top-actions">
<a class="btn head-link" href="../afiliados.html"><span>Afiliados</span></a>
<a class="btn head-link" href="../registro.html"><span>Regístrate</span></a>
<button class="nav-toggle">Menú</button></div></header>
<nav id="site-nav" class="nav" aria-label="Principal">
<!-- menu:inicio --><a href="/tienda/">Tienda</a><!-- menu:fin -->
</nav>
<main id="contenido"><p>Texto educativo conservado.</p>
<a href="/tienda/manual-de-ejemplo/">Enlace citado dentro del cuerpo, no tocar</a></main>
        <footer class="foot"><p><!--email_off--><a href="mailto:ventas@granjarentable.com">ventas@granjarentable.com</a><!--/email_off--></p>
        <p class="foot-brand">Sitio</p><!-- pie-sitio:inicio --><ul><li><a href="/ebooks/">Ebooks</a></li><!-- pie-sitio:fin --></ul></footer>
        <footer class="foot"><div><p class="foot-brand">Guías en PDF</p><ul><li><a href="/ebooks/">Ebooks</a></li></ul></div>
        <p><a href="../condiciones-venta.html">Condiciones de venta</a></p></footer>
        '''
        salida, cambio = generar.aplicar_menu(original, "blog/ejemplo.html", MENU, PIE, True)
        self.assertTrue(cambio)
        self.assertNotIn("Afiliados", salida.split("</header>", 1)[0])
        self.assertNotIn("ventas@granjarentable.com", salida.split("<footer", 1)[1])
        self.assertIn("Regístrate", salida)
        self.assertIn("Texto educativo conservado.", salida)
        self.assertIn('href="/tienda/manual-de-ejemplo/"', salida)
        self.assertEqual(verificador.auditar_componentes_comunes(salida), [])

    def test_noticias_se_incluye_y_preserva_el_contenido(self):
        rel = "noticias/index.html"
        self.assertIn(rel, [ruta for ruta, _ in generar.paginas_html(ROOT)])
        original = (ROOT / rel).read_text(encoding="utf-8")
        salida, cambio = generar.aplicar_menu(original, rel, MENU, PIE, True)
        self.assertTrue(cambio)
        self.assertIn("La redacción está en marcha", salida)
        self.assertEqual(verificador.auditar_componentes_comunes(salida), [])

    def test_verificador_detecta_restos_en_componentes_pero_no_en_el_cuerpo(self):
        html = '''<header><a href="afiliados.html">Afiliados</a></header>
<nav id="site-nav"><a href="/guias.html">Guías</a></nav>
<main><a href="/tienda/ficha/">Referencia antigua en cuerpo</a></main>
<footer><a href="/guias.html">Guías</a></footer>'''
        self.assertEqual(verificador.auditar_componentes_comunes(html), ["enlace a afiliados, ebooks o tienda", "texto de promoción comercial en componente común"])


if __name__ == "__main__":
    unittest.main()
