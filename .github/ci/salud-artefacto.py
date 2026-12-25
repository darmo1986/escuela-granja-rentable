#!/usr/bin/env python3
"""Verifica noindex de sanidad donde cuenta: la copia producida por Jekyll."""
from pathlib import Path
import hashlib
import json
import re
import sys
import unittest

from sitemap import Metadatos, ORIGEN, RETIRABLE, xml_urls

PATRON = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
COR = "blog/coriza-infecciosa-moquillo-ojos.html"
PORTADA = "enfermedades.html"
MARCADORES = ("indexacionClinica", "indexacionVerificada")
RECUENTOS = (29, 10, 8)
# Instantáneas exactas del inventario histórico, anterior a las fichas clínicas.
LEGADOS = {
    "664d2ca7e41e9a9a55a02ee3b803e35553685a72",  # Base original de la CI.
    "d6942a3908efa6abf3489a4163c60e850f2f57b2",  # #706: limpieza editorial y navegación.
}


def comprobar_marcador(datos, blob):
    if all(datos.get(campo) is False for campo in MARCADORES):
        return True
    if blob in LEGADOS and all(campo not in datos for campo in MARCADORES):
        return False
    raise ValueError("Se requieren indexacionClinica=false e indexacionVerificada=false.")


def rutas_inventario(clinico, bienestar):
    def slug(value):
        if not isinstance(value, str) or not PATRON.fullmatch(value):
            raise ValueError(f"Slug no válido: {value!r}")
        return value

    comprobar_marcador(clinico, None)
    archivos = [f"enfermedades/{slug(item['id'])}.html" for item in clinico["articulos"]]
    categorias = [f"enfermedades/categoria/{slug(item['id'])}.html" for item in clinico["categorias"]]
    orientativas = [f"enfermedades/bienestar-{slug(item['slug'])}.html" for item in bienestar]
    rutas = archivos + categorias + orientativas + [COR, PORTADA]
    recuentos = (len(archivos), len(categorias), len(orientativas))
    if recuentos != RECUENTOS or len(rutas) != len(set(rutas)):
        raise ValueError(f"Se esperaban rutas únicas para {RECUENTOS} (fichas, categorías, bienestar), recibidas {recuentos}")
    return rutas, recuentos


def pagina_retenida(ruta, texto, sitemap):
    errores = []
    lector = Metadatos()
    lector.feed(texto)
    if not lector.noindex:
        errores.append(f"HTML de revisión sin noindex, aunque su URL falte del sitemap: {ruta}")
    if ORIGEN + "/" + ruta in sitemap:
        errores.append(f"URL de revisión incluida en sitemap: {ruta}")
    return errores


class Regresiones(unittest.TestCase):
    def test_solo_inventario_legado_exacto_puede_omitir_marcador(self):
        for legado in LEGADOS:
            self.assertFalse(comprobar_marcador({}, legado))
        datos = dict.fromkeys(MARCADORES, False)
        self.assertTrue(comprobar_marcador(datos, 'otro'))
        with self.assertRaises(ValueError):
            comprobar_marcador({}, 'otro')
        for campo in MARCADORES:
            for valor in (True, None, 0, 'false'):
                with self.subTest(campo=campo, valor=valor), self.assertRaises(ValueError):
                    comprobar_marcador({**datos, campo: valor}, 'otro')
            parcial = datos.copy()
            del parcial[campo]
            with self.assertRaises(ValueError):
                comprobar_marcador(parcial, next(iter(LEGADOS)))

    def test_inventario_completo_con_coriza_y_portada(self):
        datos = dict.fromkeys(MARCADORES, False)
        datos['articulos'] = [{'id': f'ficha-{i}'} for i in range(29)]
        datos['categorias'] = [{'id': f'grupo-{i}'} for i in range(10)]
        bienestar = [{'slug': f'fase-{i}'} for i in range(8)]
        rutas, _ = rutas_inventario(datos, bienestar)
        self.assertEqual(len(set(rutas)), 49)
        self.assertIn(COR, rutas)
        self.assertIn(PORTADA, rutas)
        with self.assertRaises(ValueError):
            rutas_inventario(datos, bienestar[:-1])
        datos['articulos'][-1] = datos['articulos'][0]
        with self.assertRaises(ValueError):
            rutas_inventario(datos, bienestar)

    def test_excepcion_de_portada_exige_ruta_exacta(self):
        self.assertIsNotNone(RETIRABLE.fullmatch(ORIGEN + "/" + PORTADA))
        for otra in ("enfermedades/", "enfermedades-otra.html", "enfermedades.html?x=1", "normativa-avicola/index.html"):
            self.assertIsNone(RETIRABLE.fullmatch(ORIGEN + "/" + otra))

    def test_detecta_ficha_nueva_indexable_que_no_aparece_en_xml(self):
        nueva = "enfermedades/bienestar-ficha-nueva-local.html"
        self.assertTrue(pagina_retenida(nueva, '<meta name="robots" content="index,follow">', {}))
        self.assertEqual(pagina_retenida(nueva, '<meta name="robots" content="noindex,follow">', {}), [])
        self.assertTrue(pagina_retenida(nueva, '<meta name="robots" content="noindex,follow">', {ORIGEN + "/" + nueva}))


def main():
    if not unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Regresiones)).wasSuccessful():
        return 1
    candidata = Path(sys.argv[1])
    fuentes = candidata / "_fuentes/enfermedades"
    salida = candidata / "_site"
    cargar = lambda archivo: json.loads((fuentes / archivo).read_text(encoding="utf-8"))
    raw = (fuentes / "articulos.json").read_bytes()
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    clinico = json.loads(raw)
    if not comprobar_marcador(clinico, blob):
        print("### Puerta sanitaria de noindex: inventario legado exacto sin marcador")
        return 0
    rutas, (articulos, categorias, orientativas) = rutas_inventario(clinico, cargar("bienestar.json"))
    mapa = xml_urls(salida / "sitemap.xml")
    errores = []
    for ruta in rutas:
        archivo = salida / ruta
        if not archivo.is_file():
            errores.append(f"Falta HTML construido: {ruta}")
        else:
            errores.extend(pagina_retenida(ruta, archivo.read_text(encoding="utf-8"), mapa))
    print("### Puerta sanitaria en HTML producido por Jekyll")
    print(f"- {len(rutas)} rutas esperadas: {articulos} fichas clínicas, {categorias} categorías, {orientativas} de bienestar, coriza del blog y portada.")
    for error in errores:
        print(f"- Fallo: {error}")
    if not errores:
        print("- Todas existen, llevan noindex y están ausentes del sitemap.")
    return bool(errores)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as err:
        print(f"### Puerta sanitaria: error\n\n- {err}")
        sys.exit(1)
