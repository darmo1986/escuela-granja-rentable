#!/usr/bin/env python3
"""Pruebas de la app instalable (PWA). No publican nada en el sitio."""
import base64
import importlib.util
import json
import struct
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


pwa = cargar("aplicar_pwa", RAIZ / "blog" / "aplicar_pwa.py")
iconos = cargar("iconos_pwa", RAIZ / "blog" / "iconos_pwa.py")

PAGINA = ('<!doctype html><html><head><title>x</title>\n</head>'
          '<body><p>hola</p>\n</body></html>')

MANIFIESTOS = [
    "manifest.webmanifest",
    "manifest-calculadora.webmanifest",
    "manifest-hoja-puesta.webmanifest",
    "manifest-calculadoras.webmanifest",
    "app-gallinas/manifest.webmanifest",
    "app-codornices/huevos/manifest.webmanifest",
    "app-codornices/carne/manifest.webmanifest",
]


class TestAplicarPwa(unittest.TestCase):
    def test_pagina_general(self):
        salida = pwa.aplicar_pwa("index.html", PAGINA)
        self.assertIn('href="manifest.webmanifest"', salida)
        self.assertIn('src="js/pwa.js?v=20261218-pwa"', salida)
        self.assertIn('href="img/apple-touch-icon.png"', salida)

    def test_recursos_desde_una_ruta_inexistente(self):
        salida = pwa.aplicar_pwa("404.html", PAGINA)
        self.assertIn('href="/manifest.webmanifest"', salida)
        self.assertIn('href="/img/apple-touch-icon.png"', salida)
        self.assertIn('src="/js/pwa.js?', salida)

    def test_cada_app_con_su_manifiesto(self):
        for rel, manifiesto in pwa.MANIFIESTOS_PWA.items():
            salida = pwa.aplicar_pwa(rel, PAGINA)
            raiz = "../" * rel.count("/")
            self.assertIn(f'href="{raiz}{manifiesto}"', salida)
            self.assertIn(f'src="{raiz}js/pwa.js', salida)

    def test_blog_usa_el_general_con_raiz(self):
        salida = pwa.aplicar_pwa("blog/ejemplo.html", PAGINA)
        self.assertIn('href="../manifest.webmanifest"', salida)

    def test_idempotente_y_respeta_lo_puesto(self):
        una = pwa.aplicar_pwa("index.html", PAGINA)
        self.assertEqual(pwa.aplicar_pwa("index.html", una), una)
        previa = PAGINA.replace(
            "</head>", '<link rel="manifest" href="manifest.webmanifest">\n</head>')
        salida = pwa.aplicar_pwa("index.html", previa)
        self.assertEqual(salida.count('rel="manifest"'), 1)
        self.assertIn("js/pwa.js", salida)

    def test_sin_cierre_no_toca(self):
        rota = "<html><head></head><body>sin cierre"
        self.assertEqual(pwa.aplicar_pwa("x.html", rota), rota)

    def test_recorrido_respeta_exclusiones(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "index.html").write_text(PAGINA, encoding="utf-8")
            (raiz / "blog" / "plantillas").mkdir(parents=True)
            (raiz / "blog" / "plantillas" / "x.html").write_text(PAGINA, encoding="utf-8")
            (raiz / "_fuentes").mkdir()
            (raiz / "_fuentes" / "x.html").write_text(PAGINA, encoding="utf-8")
            (raiz / "tienda").mkdir()
            (raiz / "tienda" / "x.html").write_text(PAGINA, encoding="utf-8")
            rels = [rel for rel, _ in pwa.paginas(raiz)]
            self.assertEqual(rels, ["index.html"])


class TestArchivosPwa(unittest.TestCase):
    def test_manifiestos_validos(self):
        for ruta in MANIFIESTOS:
            datos = json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
            self.assertTrue(datos["name"], ruta)
            self.assertTrue(datos["short_name"], ruta)
            self.assertEqual(datos["display"], "standalone", ruta)
            self.assertTrue(datos["start_url"].startswith("/"), ruta)
            tamanos = {icono["sizes"] for icono in datos["icons"]}
            self.assertIn("192x192", tamanos, ruta)
            self.assertIn("512x512", tamanos, ruta)
            propositos = {icono.get("purpose", "any") for icono in datos["icons"]}
            self.assertIn("maskable", propositos, ruta)

    def test_iconos_existen_y_miden_bien(self):
        # Los PNG viajan en base64 dentro de blog/iconos_pwa.py y
        # aplicar_pwa.py los escribe en img/ en cada publicación.
        for nombre, lado in (("icon-192.png", 192), ("icon-512.png", 512),
                             ("icon-maskable-512.png", 512),
                             ("apple-touch-icon.png", 180)):
            datos = base64.b64decode(iconos.ICONOS_PWA["img/" + nombre])
            self.assertEqual(datos[:8], b"\x89PNG\r\n\x1a\n", nombre)
            # IHDR: ancho y alto van en los bytes 16-24, en big-endian.
            self.assertEqual(struct.unpack(">II", datos[16:24]), (lado, lado), nombre)

    def test_service_worker_prudente(self):
        sw = (RAIZ / "sw.js").read_text(encoding="utf-8")
        self.assertIn('peticion.method !== "GET"', sw)
        self.assertIn('url.origin !== self.location.origin', sw)
        self.assertIn('addEventListener("fetch"', sw)
        self.assertIn('"gr-pwa-v3"', sw)

    def test_registro_e_instalacion(self):
        js = (RAIZ / "js" / "pwa.js").read_text(encoding="utf-8")
        self.assertIn('register("/sw.js")', js)
        self.assertIn("beforeinstallprompt", js)
        self.assertIn("data-instalar-app", js)


if __name__ == "__main__":
    unittest.main()
