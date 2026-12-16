"""Comprueba el selector de venta, el legado #647 y la capacidad del borrador."""
import re
from hashlib import sha256
from decimal import Decimal
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
RUTA = "normativa-avicola/index.html"
RETIRADAS = {"cuba", "guinea-ecuatorial", "paraguay", "puerto-rico", "republica-dominicana", "venezuela"}
PARCIALES = {"bolivia", "costa-rica", "guatemala", "honduras", "nicaragua", "panama"}
# Texto original publicado en #647, idéntico al de main eca6b96.
HUELLAS_647 = {
    "espana": "9049086abdffc2357b71ce68a05b001e1065992cc54248a44468d3d621161bcb",
    "colombia": "a9b0229f3c4c92adee0999bb0cd43ff915c9ef13316f41e90750c6e4214c7493",
    "ecuador": "70c28eb5a5a3088a10905d28d8d93f0e3fa60e27733672ea6cdfecbd8aa16e16",
    "peru": "bc6239ec0cd5e872bc80531c7053213e2260945b28ad251201629a3c27481990",
    "argentina": "59fe730ff2cc35cc11856b7b96a5c0296290e33674bfd495e852c3e7c0f12e85",
    "uruguay": "532aeab101674a9636c3bdf294913b850e40600aa1c46ad051838b0fb7357e8b",
    "chile": "860ba77ad2d613e76a40c1093f44a0f943fbe34fd55463b4b59e3321811d48ae",
    "el-salvador": "1e37cc9bf115ceded472ff297d26140b566158a501f05793fe3e5ee5468581b9",
    "mexico": "4758be49dd837208dc01f32726d4b374467bcffb849d2bc578381cd573a70aee",
    "estados-unidos": "c9994214db54f0d318022d58228e9e53d5e4f13e74e83ff09154c004f0ad0ae5"
}


def comprobar_ambitos(html):
    ids = re.findall(r' id="([^"]+)"', html)
    assert len(set(ids)) == len(ids)
    assert set(re.findall(r'href="#([^"]+)"', html)) <= set(ids)
    for destino in ("carne", "mesa", "incubacion", "vivas", "capacidad"):
        assert f'href="#{destino}"' in html
    fichas = {m[1]: m[0] for m in re.finditer(r'<article id="([^"]+)">.*?</article>', html, re.S)}
    assert set(fichas) == set(HUELLAS_647) | PARCIALES
    for territorio, huella in HUELLAS_647.items():
        assert sha256(fichas[territorio].encode("utf-8")).hexdigest() == huella, territorio

    selector = re.search(r'<nav[^>]+id="paises"[^>]*>.*?</nav>', html, re.S).group()
    cuadricula = re.search(r'<div class="indice">(.*?)</div>', selector, re.S).group(1)
    entradas = re.findall(r'href="#([^"]+)"', cuadricula)
    assert len(entradas) == len(set(entradas)) == 16
    assert set(entradas) == set(fichas)
    assert not RETIRADAS.intersection(ids)
    for territorio in PARCIALES:
        ficha = fichas[territorio]
        assert '<p class="alcance">' in ficha and 'href="https://' in ficha
        assert '<time datetime="' in ficha or 'Revisión:</strong>' in ficha

    # Anexo I del RD 637/2021. Revisar también los factores al cambiar la norma.
    factores = {
        "Pollo de engorde": "0.003", "Gallina ponedora": "0.005",
        "Gallina reproductora pesada": "0.005", "Gallina reproductora ligera": "0.004",
        "Codorniz reproductora o ponedora": "0.0009", "Codorniz de engorde": "0.0004",
        "Pato reproductor": "0.006", "Pato de engorde": "0.003",
        "Pavo reproductor": "0.01", "Pavo de engorde": "0.005",
    }
    filas = re.findall(r'<tr>(<td data-campo="Ave y actividad">.*?)</tr>', html, re.S)
    for fila in filas:
        ave, factor, autoconsumo, reducida = re.findall(r'<td [^>]+>([^<]+)</td>', fila)
        ugm = Decimal(factor.replace(",", "."))
        assert ugm == Decimal(factores.pop(ave)), ave
        for plazas, limite in ((autoconsumo, "0.15"), (reducida, "0.75")):
            n = int(plazas.replace(".", ""))
            assert ugm * n <= Decimal(limite) < ugm * (n + 1), ave
    assert not factores, factores


def comprobar():
    html = (RAIZ / RUTA).read_text(encoding="utf-8")
    comprobar_ambitos(html)
    print("Normativa: diez fichas originales íntegras, seis parciales y seis retiradas; anclas y capacidades correctas.")


if __name__ == "__main__":
    comprobar()
