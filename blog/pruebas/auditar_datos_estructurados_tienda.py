#!/usr/bin/env python3
"""Auditoría de solo lectura de tienda afiliada: no modifica ni publica archivos.

Ejecutar: python3 blog/pruebas/auditar_datos_estructurados_tienda.py
No sustituye la prueba de resultados enriquecidos ni los informes de Google.
"""
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SITIO = "https://granjarentable.com/"
CAMPOS = {"offers", "aggregateRating", "review", "hasMerchantReturnPolicy", "shippingDetails"}


class Marcado(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=False)
        self.bloques = []
        self.actual = None
        self.tarjetas = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("type", "").lower() == "application/ld+json":
            self.actual = []
        if tag == "article" and "data-t-card" in attrs and "data-cat" in attrs:
            self.tarjetas += 1

    def handle_data(self, data):
        if self.actual is not None:
            self.actual.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.actual is not None:
            self.bloques.append(json.loads("".join(self.actual)))
            self.actual = None


def nodos(valor):
    if isinstance(valor, dict):
        yield valor
        for v in valor.values():
            yield from nodos(v)
    elif isinstance(valor, list):
        for v in valor:
            yield from nodos(v)


def comercial(bloques):
    encontrados = set()
    for b in bloques:
        for obj in nodos(b):
            tipo = obj.get("@type", [])
            tipos = [tipo] if isinstance(tipo, str) else tipo
            if isinstance(tipos, list):
                encontrados.update(t for t in tipos if t in {"Product", "Offer", "AggregateOffer", "Review", "AggregateRating"})
            encontrados.update(CAMPOS.intersection(obj))
    return sorted(encontrados)


def auditar():
    cat = json.loads((RAIZ / "tienda/catalogo.json").read_text(encoding="utf-8"))
    shop = Marcado(RAIZ / "tienda/index.html")
    listas = [x for b in shop.bloques for x in nodos(b) if x.get("@type") == "ItemList"]
    errores = []
    if len(listas) != 1:
        return ["Debe existir un único ItemList de catálogo"]
    item = listas[0]
    enlaces = [x.get("url") for x in item.get("itemListElement", [])]
    esperados = [SITIO + "tienda/p/" + x["slug"] + "/" for x in cat]
    if not (len(cat) == len(set(x["asin"] for x in cat)) == len(set(esperados))):
        errores.append("ASIN o slug duplicados en catálogo")
    if Counter(enlaces) != Counter(esperados):
        errores.append("URLs de ItemList y catálogo no coinciden")
    if item.get("numberOfItems") != len(cat) or shop.tarjetas != len(cat):
        errores.append("Recuento de ItemList, tarjetas y catálogo no coincide")
    print("Catálogo: %d; ItemList: %d; tarjetas: %d" % (len(cat), len(enlaces), shop.tarjetas))
    if comercial(shop.bloques):
        errores.append("Marcado comercial inesperado en índice afiliado")
    tipos = Counter()
    for p in cat:
        ruta = RAIZ / "tienda/p" / p["slug"] / "index.html"
        if not ruta.is_file():
            errores.append("Ficha ausente: " + p["slug"])
            continue
        try:
            bloques = Marcado(ruta).bloques
        except ValueError as exc:
            errores.append("JSON-LD inválido en %s: %s" % (p["slug"], exc))
            continue
        tipos.update(str(b.get("@type", "graph")) for b in bloques if isinstance(b, dict))
        campos = comercial(bloques)
        if campos:
            errores.append("%s: revisar marcado comercial %s" % (p["slug"], ", ".join(campos)))
    print("Tipos JSON-LD de fichas activas:", dict(tipos))
    print("Comprobación de fuente, no validación oficial de Google.")
    return errores


if __name__ == "__main__":
    fallos = auditar()
    for fallo in fallos:
        print(fallo)
    raise SystemExit(1 if fallos else 0)
