# -*- coding: utf-8 -*-
"""Genera la tienda de afiliados de Amazon (HTML estático, sin precios).

Lee catalogo-origen.csv y escribe tienda/, tienda.html y el bloque del sitemap.
No publica la web. Uso: python3 _fuentes/tienda/construir.py
"""
import csv
import json
import re
import shutil
import sys
import unicodedata
from urllib.parse import urlsplit
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from textos import CLAVES, NOMBRE_PUBLICO, SECCIONES  # noqa: E402
from editorial import CRITERIOS, enriquecer  # noqa: E402
from pulir import AVISO_FICHA, AVISO_VET, EXCLUIR, FUSION, REDIR_FIJAS, VET_CATS, preparar, problemas_de_texto  # noqa: E402

SITIO = "https://granjarentable.com"
AVISO = ("Como afiliado de Amazon, Granja Rentable gana comisiones por compras que cumplan los requisitos. "
         "La compra se hace en Amazon, no en esta web.")
SOLO_SI_UNICOS = {"B092W338NC", "B0H5J3F9XD", "B0G6RSQ4XX", "B0DKN6TZB6"}
# Los 14 productos prioritarios de pablo (fichas-seo/productos_prioritarios_3_ventas.md):
# concentran el esfuerzo editorial para las 3 ventas cualificadas. El orden es
# el de la lista: agua, comida, incubación, calor, protección y puesta.
PRIORITARIOS = [
    "B00P9EJLSO", "B016AFYT4Q", "B00TXX20GW", "B07MQW8MQK", "B0793HHZ1L",
    "B01N56NGS8", "B00D458L9K", "B07NJZM1F5", "B0CP83KPD2", "B0BL3ZMNX4",
    "B0DLTMQJ77", "B01MFE2ASJ", "B0FJ7RQ6RB", "B000HHQDPM",
]
VERSION = "20261120-rapida"
VERSION_BUSCADOR = "20261123familias"


def esc(texto):
    return (str(texto)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;"))


def normalizar(texto):
    t = unicodedata.normalize("NFD", str(texto))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip().lower()


def slugify(texto):
    t = normalizar(texto)
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:72].strip("-") or "producto"


def frases(texto):
    texto = re.sub(r"\s+", " ", (texto or "").strip())
    if not texto:
        return []
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", texto) if p.strip()]


def partir(texto):
    explicacion, recomendacion = [], []
    for frase in frases(texto):
        if recomendacion or re.match(r"^(La|Lo|Las|Los)\s+recomendamos\b", frase) or re.match(r"^(Ojo|Nota)\s*:", frase):
            recomendacion.append(frase)
        else:
            explicacion.append(frase)
    return explicacion, recomendacion


def nombre_cat(csv_nombre):
    return NOMBRE_PUBLICO.get(csv_nombre, csv_nombre)


def ld(obj):
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return raw.replace("<", "\\u003c")


def bloque(html, inicio, fin):
    i = html.find(inicio)
    if i < 0:
        raise SystemExit(f"No encuentro {inicio}")
    j = html.find(fin, i)
    if j < 0:
        raise SystemExit(f"No cierra {inicio}")
    return html[i:j + len(fin)]


def raiz_de(rel):
    return "../" * rel.count("/")


def prefijar(html, raiz):
    def una(m):
        url = m.group(1)
        if url.startswith(("http://", "https://", "mailto:", "#", "tel:")):
            return m.group(0)
        return f'href="{raiz}{url}"'
    return re.sub(r'href="([^"]*)"', una, html)


def menu_de(raiz):
    menu = (RAIZ / "blog" / "plantillas" / "menu.html").read_text(encoding="utf-8")
    menu = menu.replace("@@RAIZ@@", raiz).replace(' aria-current="page"', "")
    return menu.replace('data-nav="tienda"', 'data-nav="tienda" aria-current="page"', 1).strip("\n")


def pie_de(raiz):
    pie = (RAIZ / "blog" / "plantillas" / "pie-sitio.html").read_text(encoding="utf-8")
    return pie.replace("@@RAIZ@@", raiz).strip("\n")


def banner_ebooks(raiz):
    """La tienda ya no vende ebooks. Un enlace lleva a /ebooks/."""
    return f'<aside class="t-ebooks-banner">\n<a href="{raiz}ebooks/">Nuestros ebooks a 3 USD →</a>\n</aside>'


def stripe_js():
    src = (RAIZ / "ebooks" / "index.html").read_text(encoding="utf-8")
    m = re.search(r"<script>\s*\(function \(\) \{[\s\S]*?data-stripe-ebook[\s\S]*?</script>", src)
    if not m:
        raise SystemExit("No encuentro el script de Stripe de los ebooks")
    return m.group(0)


def cargar():
    ruta = Path(__file__).resolve().parent / "catalogo-origen.csv"
    with ruta.open(newline="", encoding="utf-8") as fh:
        filas = list(csv.DictReader(fh))
    asins = [fila["ASIN"].strip() for fila in filas]
    if not asins or len(set(asins)) != len(asins) or any(not re.fullmatch(r"[A-Z0-9]{10}", asin) for asin in asins):
        raise SystemExit("El catálogo de origen contiene identificadores ASIN vacíos, inválidos o duplicados")
    por_cat = defaultdict(list)
    for fila in filas:
        por_cat[fila["categoria"].strip()].append(fila)
    quedan, excluidos = [], []
    for fila in filas:
        asin = fila["ASIN"].strip()
        cat = fila["categoria"].strip()
        if asin in EXCLUIR:
            excluidos.append({
                "asin": asin,
                "categoria": cat,
                "motivo": f"duplicado de {EXCLUIR[asin]}: mismas estrellas y reseñas; se queda el otro",
            })
            continue
        if asin in SOLO_SI_UNICOS and normalizar(fila.get("excepcion_4_0") or "") != "si" and len(por_cat[cat]) != 1:
            excluidos.append({
                "asin": asin,
                "categoria": cat,
                "motivo": "4,2 estrellas y no es el único de su categoría",
            })
            continue
        if "tag=granjarentabl-20" not in fila["url_afiliado"] or "amazon.com" not in fila["url_afiliado"]:
            raise SystemExit(f"Enlace de afiliado raro en {asin}")
        quedan.append(fila)
    return quedan, excluidos, por_cat


def claves_especificas(cat, titulo, nombre):
    """Sinónimos de búsqueda inferidos del nombre del artículo, no de su categoría."""
    palabras = normalizar(titulo)
    nombre_completo = normalizar(f"{titulo} {nombre}")
    claves = []
    if cat == "Comederos":
        if re.search(r"\b(bucket|pail)\b", nombre_completo):
            claves.append("cubo")
        if re.search(r"\btreadle\b", nombre_completo):
            claves.append("pedal")
        if re.search(r"\b(?:rat|rodent)[ -]proof\b", nombre_completo):
            claves.append("antirratas")
    elif cat == "Huevos y venta":
        if (
            re.search(r"\b(?:carton(?:es|s)?|hueveras?|estuches?|envases?)\b", palabras)
            and not re.search(r"\betiquetas?\b", palabras.split(",")[0])
            and not re.match(r"etiquetas?\b", palabras)
        ):
            claves.append("huevera")
        if re.search(r"\b(?:para|de|capacidad de) (?:una )?(?:docena|doce|12)\b", palabras) and not re.search(r"\b(?:media docena|codorniz)\b", palabras):
            claves.append("docena")
    return claves


def armar(filas):
    secciones = {cat: (sid, titulo) for sid, titulo, cats in SECCIONES for cat in cats}
    if set(secciones) != set(CLAVES):
        raise SystemExit("SECCIONES y CLAVES no cubren las mismas categorías")
    for origen, destino in FUSION.items():
        if destino not in secciones:
            raise SystemExit(f"La fusión {origen} → {destino} no existe")
    productos = []
    slugs = {}
    fallos = []
    for fila in filas:
        asin = fila["ASIN"].strip()
        origen = fila["categoria"].strip()
        cat_csv = FUSION.get(origen, origen)
        if cat_csv not in secciones:
            raise SystemExit(f"Categoría sin sección: {cat_csv}")
        cat = nombre_cat(cat_csv)
        texto = preparar(fila)
        vet = texto["vet"] or cat_csv in VET_CATS
        explicacion = sin_valoracion(texto["explicacion"])
        recomendacion = sin_valoracion(texto["recomendacion"])
        fallos.extend(problemas_de_texto(
            asin, texto["titulo"], explicacion, recomendacion, vet))
        # Mantén las URL de las fichas cuyo título comercial ha cambiado.
        base = {
            "B0BH2QQT9K": "seis-bocas-para-comedero-de-cubo-zenxyhoc-con-sierra-de-corona",
            "B01GA7JYYE": "guantes-de-piel-wells-lamont-2-pares",
            "B09WMXLJTX": "camara-de-fototrampeo-4g-lte-2-5k-vision-360-con-sim",
            "B0CPF53QV3": "malla-hardware-cloth-de-1-2-pulgada-36-pulgadas-por-100-pies",
            "B0BZDWX4XY": "malla-hardware-cloth-goldpeak-1-2-36-x-50-ft-calibre-19",
            "B01N5HJ4JM": "grit-para-pollitos-manna-pro-con-probioticos-5-lb",
            "B01L0068NG": "amprolio-durvet-ampromed-9-6-generico-de-corid-1-galon",
            "B0B5ZSYRYK": "anillas-numeradas-multicolor-de-16-mm-para-identificar-gallinas-60-unida",
            "B08BC54KNL": "cesta-de-alambre-para-huevos-con-tapa-en-forma-de-gallina",
        }.get(asin, slugify(texto["titulo"]))
        slug = base
        n = 2
        while slug in slugs:
            slug = f"{base}-{n}"
            n += 1
        slugs[slug] = asin
        sid, seccion = secciones[cat_csv]
        imagen = texto.get("imagen") or ""
        if imagen.startswith("img/productos/amazon/") or imagen.startswith(
            "img/productos/referencias/"
        ):
            raise SystemExit(
                f"Imagen comercial prohibida en {asin}: {imagen} "
                "(las fotos de Amazon no pueden alojarse en la web; "
                "usa una ilustración propia en img/productos/)"
            )
        productos.append({
            "asin": asin,
            "slug": slug,
            "titulo": texto["titulo"],
            "nombre": re.sub(r"\s+", " ", fila["nombre"]).strip(),
            "categoria_csv": cat_csv,
            "categoria_origen": origen,
            "categoria": cat,
            "categoria_slug": slugify(cat),
            "seccion_id": sid,
            "seccion": seccion,
            "url": fila["url_afiliado"].strip(),
            "explicacion": explicacion,
            "recomendacion": recomendacion,
            "recomendacion_escrita": recomendacion,
            "imagen": imagen,
            "imagen_alt": fila.get("imagen_alt") or texto["titulo"],
            "origen": texto["origen"],
            "claves": " ".join(sorted(set(
                CLAVES[cat_csv].split() + CLAVES.get(origen, "").split()
                + claves_especificas(cat_csv, texto["titulo"], fila["nombre"])
            ))) if cat_csv in {"Comederos", "Huevos y venta"} else (CLAVES[cat_csv] + " " + CLAVES.get(origen, "")).strip(),
            "unico_42": asin in SOLO_SI_UNICOS,
            "vet": vet,
            "aviso_vet": vet or asin in AVISO_FICHA,
        })
    if fallos:
        raise SystemExit("\n".join(fallos[:40]))
    for producto in productos:
        enriquecer(producto)
        if producto["asin"] == "B0BH2QQT9K":
            ajuste = json.loads((Path(__file__).parent / "ajustes-ventas-20261206.json").read_text(encoding="utf-8"))["zenxyhoc"]
            for k in ("encaje", "comprobar_compra", "consejos_uso", "descripcion_larga", "recomendacion", "explicacion"):
                producto[k] = ajuste[k]
            producto["claves"] = " ".join(ajuste["claves"])
    productos.sort(key=lambda p: p["titulo"].casefold())
    return productos


_CITA_VALORACION = re.compile(r"estrella|reseñ|valorad|valoraci|★", re.I)


def sin_valoracion(frases):
    return [f for f in frases if f and not _CITA_VALORACION.search(f)]


def seccion_texto(atributo, titulo, frases):
    if not frases:
        return ""
    return (
        f'<section class="t-bloque" {atributo}>\n'
        f"<h2>{esc(titulo)}</h2>\n"
        f"{ps(frases)}\n"
        f"</section>"
    )


MODELOS_CONTRASTADOS = {
    'B00P9EJLSO': ('PPF7 de 7 galones',
        'https://miller-mfg.com/products/plastic-poultry-waterer-lg?variant=45586289819950'),
    'B07MQW8MQK': ('RentACoop de 25 lb',
        'https://rentacoop.com/products/rentacoop-automatic-metal-treadle-feeder-outdoor-use-rainproof-suitable-for-chicken-bantams-poultry-pheasants-ducks-and-fowl'),
    'B00TXX20GW': ('Grandpa’s de 40 lb',
        'https://grandpasfeeders.com/products/grandpas-large-automatic-feeder'),
    'B005BV1WLE': ('HB-60P de 2 galones',
        'https://farminnovators.com/products/heated-2-gallon-poultry-drinker/'),
    'B07CRHYKJF': ('HB-60P de 2 galones',
        'https://farminnovators.com/products/heated-2-gallon-poultry-drinker/'),
    'B0DLTMQJ77': ('Hen’s Choice de 2 huecos, 21″',
        'https://rolloutnestbox.com/products/hens-choice%E2%84%A2-roll-out-chicken-nest-box-roll-away-chicken-nesting-box-2-compartment-21'),
}


def boton_amazon(p):
    modelo = MODELOS_CONTRASTADOS.get(p["asin"])
    url = p["url"]
    etiqueta = "Ver precio en Amazon"
    fabricante = ""
    if modelo:
        nombre, oficial = modelo
        url += "&th=1&psc=1"
        etiqueta = f"Ver {nombre} en Amazon"
        fabricante = f'\n<a class="btn sec" href="{esc(oficial)}">Ver {esc(nombre)} en la web del fabricante</a>'
    return (
        f'<a class="btn gold t-amazon" href="{esc(url)}" rel="sponsored nofollow noopener" target="_blank">'
        f'{esc(etiqueta)}<span class="sr"> (se abre en Amazon)</span></a>{fabricante}'
    )


def botones_amazon(p):
    # Un único destino comercial: la ficha de producto, sin prometer una pestaña de reseñas.
    acciones = f'<div class="t-acciones">\n{boton_amazon(p)}\n</div>'
    if p["asin"] == "B0DLTMQJ77":
        medidas = (
            "El nidal Hen’s Choice de esta ficha tiene dos huecos y mide 21 pulgadas. "
            "El modelo de tres huecos mide 36 pulgadas. "
            "Comprueba el tamaño seleccionado en Amazon antes de comprar."
        )
        return f"<p>{medidas}</p>\n{acciones}"
    return acciones


def html_descripcion_larga(texto):
    """Pinta ## y ### si hay texto. Vacío no añade nada a la página."""
    texto = (texto or "").strip()
    if not texto:
        return ""
    bloques = []
    parrafo = []
    lista_abierta = False

    def volcar():
        if parrafo:
            bloques.append("<p>" + esc(" ".join(parrafo)) + "</p>")
            parrafo.clear()

    for linea in texto.splitlines():
        linea = linea.strip()
        if lista_abierta and linea and not linea.startswith("- "):
            bloques.append("</ul>")
            lista_abierta = False
        if linea.startswith("- "):
            volcar()
            if not lista_abierta:
                bloques.append("<ul>")
                lista_abierta = True
            bloques.append(f"<li>{esc(linea[2:])}</li>")
            continue
        if linea.startswith("### "):
            volcar()
            bloques.append(f"<h3>{esc(linea[4:].strip())}</h3>")
        elif linea.startswith("## "):
            volcar()
            bloques.append(f"<h2>{esc(linea[3:].strip())}</h2>")
        elif not linea:
            volcar()
        else:
            parrafo.append(linea)
    volcar()
    if lista_abierta:
        bloques.append("</ul>")
    if not bloques:
        return ""
    return '<section class="t-larga" data-descripcion-larga>\n' + "\n".join(bloques) + "\n</section>"


def ps(frases_lista):
    return "\n".join(f"<p>{esc(f)}</p>" for f in frases_lista)


def data_q(p):
    campos = [p["titulo"], p["categoria"], p["nombre"], p["claves"], p["asin"]]
    # Los consejos de compra pueden mencionar formatos ajenos a la ficha.
    if p["categoria_csv"] not in {"Comederos", "Huevos y venta"}:
        campos.extend((" ".join(p["explicacion"]), " ".join(p["recomendacion"])))
    blob = " ".join(campos)
    # El buscador trabaja con palabras sueltas: conservar cada palabra una vez
    # elimina repeticiones del HTML sin perder coincidencias por término.
    omitidas = {"de", "del", "la", "el", "los", "las", "para", "con", "y", "en", "un", "una"}
    palabras = re.findall(r"[a-z0-9]+", normalizar(blob))
    vistas = set()
    indice = []
    for palabra in palabras:
        if palabra not in omitidas and palabra not in vistas:
            indice.append(palabra)
            vistas.add(palabra)
    return esc(" ".join(indice))


def figura_imagen(p, raiz, movil=False):
    imagen = p.get("imagen")
    if not imagen:
        return ""
    pie = "Foto del producto" if imagen.startswith("img/productos/amazon/") else "Ilustración generada con IA"
    if imagen.endswith("-esquema.svg"):
        pie = "Esquema propio orientativo. No es una fotografía del producto."
    if imagen.startswith("img/productos/referencias/"):
        pie = "Ilustración de uso generada con IA. Consulta el modelo exacto en Amazon."
    foto = (
        f'<img src="{raiz}{esc(imagen)}" '
        f'alt="{esc(p.get("imagen_alt") or p["titulo"])}" loading="lazy" width="800" height="600" decoding="async">'
    )
    if movil and imagen.endswith(".webp"):
        # Solo los destacados. Si cambia una foto y faltan sus versiones,
        # conserva el original: nunca generes referencias a archivos ausentes.
        variantes = [(imagen[:-5] + f"-movil-{w}.webp", w) for w in (416, 704)]
        if all((RAIZ / ruta).is_file() for ruta, _ in variantes):
            srcset = ", ".join(f"{raiz}{esc(ruta)} {w}w" for ruta, w in variantes)
            foto = (
                f'<picture><source data-t-foto-movil media="(max-width: 719px)" type="image/webp" '
                f'srcset="{srcset}" sizes="calc(100vw - 4rem)">{foto}</picture>'
            )
    return f'<figure class="t-foto">{foto}<figcaption>{pie}</figcaption></figure>'


def tarjeta(p, raiz, nivel, movil=False):
    href = f"{raiz}tienda/p/{p['slug']}/"
    cat_href = f"{raiz}tienda/c/{p['categoria_slug']}/"
    foto = figura_imagen(p, raiz, movil=movil)
    foto = f"{foto}\n" if foto else ""
    return f'''<article class="t-card" data-t-card data-cat="{esc(p["categoria_slug"])}" data-sec="{esc(p["seccion_id"])}" data-q="{data_q(p)}">
<div class="t-marca"><span>{esc(p["categoria"])}</span></div>
{foto}<{nivel}><a href="{href}">{esc(p["titulo"])}</a></{nivel}>
{f'<p class="t-por-que">{esc(" ".join(p["recomendacion"]))}</p>' if p["recomendacion"] else ""}
<div class="t-acciones"><a class="btn sec t-detalle" href="{href}">Ver ficha y criterios<span class="sr">: {esc(p["titulo"])}</span></a>
{boton_amazon(p)}</div>
<p><a href="{cat_href}">{esc(p["categoria"])}</a></p>
</article>'''


def tarjeta_destacada(p, raiz):
    """La misma tarjeta, pero fuera del buscador: sin data-t-card/data-q.

    El bloque destacado es editorial y queda siempre visible arriba; si llevara
    data-t-card, tienda.js lo contaría (169 de 183) y lo filtraría con el resto.
    Usa la recomendación escrita (recomendacion_escrita): enriquecer() sustituye
    p["recomendacion"] por el encaje genérico ("Puede encajar si...") en los
    productos no auditados, y eso es lo que se veía en las 14 tarjetas.
    """
    href = f"{raiz}tienda/p/{p['slug']}/"
    cat_href = f"{raiz}tienda/c/{p['categoria_slug']}/"
    foto = figura_imagen(p, raiz, movil=True)
    foto = f"{foto}\n" if foto else ""
    return f'''<article class="t-card" data-t-destacado data-sec="{esc(p["seccion_id"])}">
<div class="t-marca"><span>{esc(p["categoria"])}</span></div>
{foto}<h3><a href="{href}">{esc(p["titulo"])}</a></h3>
{f'<p class="t-por-que">{esc(" ".join(p.get("recomendacion_escrita") or p["recomendacion"]))}</p>' if (p.get("recomendacion_escrita") or p["recomendacion"]) else ""}
<div class="t-acciones"><a class="btn sec t-detalle" href="{href}">Ver ficha y criterios<span class="sr">: {esc(p["titulo"])}</span></a>
{boton_amazon(p)}</div>
<p><a href="{cat_href}">{esc(p["categoria"])}</a></p>
</article>'''


def bloque_prioritarios(productos, raiz):
    """Bloque destacado con los 14 productos prioritarios, en el orden de la lista."""
    por_asin = {p["asin"]: p for p in productos}
    faltan = [asin for asin in PRIORITARIOS if asin not in por_asin]
    if faltan:
        raise SystemExit(f"Prioritarios sin ficha en el catálogo: {', '.join(faltan)}")
    cards = "\n".join(tarjeta_destacada(por_asin[asin], raiz) for asin in PRIORITARIOS)
    return f'''<section class="t-seccion t-destacados" id="destacados" aria-labelledby="destacados-titulo">
<h2 id="destacados-titulo">Los 14 imprescindibles para empezar</h2>
<p class="t-nota">Agua, comida, incubación, calor, protección y puesta: lo que de verdad necesita un gallinero, con su ficha y sus criterios. El precio se ve en Amazon.</p>
<div class="t-grid">
{cards}
</div>
</section>'''


def migas(items):
    datos = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": nombre, "item": url}
            for i, (nombre, url) in enumerate(items, start=1)
        ],
    }
    return datos


def lista(nombre, productos):
    return {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": nombre,
        "numberOfItems": len(productos),
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": p["titulo"],
             "url": f"{SITIO}/tienda/p/{p['slug']}/"}
            for i, p in enumerate(productos, start=1)
        ],
    }


def pagina(rel, titulo, descripcion, canonical, cuerpo, datos_ld, con_stripe=False):
    raiz = raiz_de(rel)
    index_html = (RAIZ / "index.html").read_text(encoding="utf-8")
    pais = bloque(index_html, '<label class="pais-bar">', "</label>")
    acciones = prefijar(bloque(index_html, '<div class="top-actions">', "</div>"), raiz)
    wa = prefijar(bloque(index_html, '<a class="wa-float"', "</a>"), raiz)
    scripts_ld = "\n".join(
        f'<script type="application/ld+json">{ld(obj)}</script>' for obj in datos_ld
    )
    stripe = stripe_js() + "\n" if con_stripe else ""
    # /tienda/ sigue recibiendo anclas y vueltas de pago de los ebooks.
    redir_ebooks = ""
    if rel == "tienda/index.html":
        redir_ebooks = """<script>
(function () {
  var q = location.search;
  var h = location.hash;
  var ids = {"#ebooks":"","#pienso-hacer":"#pienso-hacer","#pienso-elegir":"#pienso-elegir","#guia-empezar":"#guia-empezar","#alimenta-ponedoras":"#alimenta-ponedoras","#gallinas":"#gallinas"};
  var pago = /(?:^|[?&])stripe_(?:session|cancelado)=/.test(q);
  if (pago || Object.prototype.hasOwnProperty.call(ids, h)) location.replace("/ebooks/" + q + (ids[h] || ""));
})();
</script>
"""
    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descripcion)}">
<link rel="canonical" href="{esc(canonical)}">
{redir_ebooks}<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descripcion)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{SITIO}/img/og-default.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Gallinas en un gallinero de Granja Rentable">
<meta property="og:locale" content="es_419">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(titulo)}">
<meta name="twitter:description" content="{esc(descripcion)}">
<meta name="twitter:image" content="{SITIO}/img/og-default.jpg">
<meta name="theme-color" content="#1F5E2E">
<link rel="icon" href="{raiz}favicon.ico">
<link rel="icon" href="{raiz}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{raiz}img/favicon.png" sizes="64x64" type="image/png">
<link rel="stylesheet" href="{raiz}css/estilo.css?v=20261110d">
<link rel="stylesheet" href="{raiz}tienda/tienda.css?v={VERSION}">
<script src="{raiz}js/boot.js?v=20261110d"></script>
{scripts_ld}
</head>
<body data-root="{raiz}">
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top">
<div class="bar wrap">
<a class="brand" href="{raiz}index.html"><span class="brand-mark"><img class="logo-for-dark" src="{raiz}img/logo-claro.svg" alt="" width="44" height="44"><img class="logo-for-light" src="{raiz}img/logo-oscuro.svg" alt="" width="44" height="44"></span><span class="brand-name">Granja Rentable</span></a>
{acciones}
{pais}
<nav id="site-nav" class="nav" aria-label="Principal">
{menu_de(raiz)}
</nav>
</div>
</header>
<p id="ref-note" class="ref-note" hidden></p>
<main id="contenido">
{cuerpo}
</main>
{stripe}<footer class="foot">
<div class="wrap foot-grid">
<div>
<p class="foot-brand">Granja Rentable</p>
<p>Juan Pablo González García<br>NIF 78701119H<br>Calle Juan Rumeu García 6 bajo<br>38008 Santa Cruz de Tenerife, España</p>
<p><!--email_off--><a href="mailto:ventas@granjarentable.com">ventas@granjarentable.com</a><!--/email_off--></p>
</div>
<div>
<p class="foot-brand">Sitio</p>
{pie_de(raiz)}
</div>
<div>
<p class="foot-brand">Ayuda y legal</p>
<ul>
<li><a data-social="whatsapp" href="https://wa.me/34656267726?text=Hola%2C%20escribo%20desde%20el%20sitio%20de%20Granja%20Rentable">WhatsApp +34 656 267 726</a></li>
<li><a data-social="youtube" href="https://www.youtube.com/@GranjaRentable">YouTube</a></li>
<li><a data-social="facebook" href="https://www.facebook.com/GranjaRentable">Facebook</a></li>
<li><a href="{raiz}aviso-legal.html">Aviso legal</a></li>
<li><a href="{raiz}privacidad.html">Privacidad</a></li>
<li><a href="{raiz}cookies.html">Cookies</a></li>
<li><a href="{raiz}condiciones-venta.html">Condiciones de venta</a></li>
<li><a href="{raiz}afiliados-condiciones.html">Condiciones de afiliados</a></li>
<li><a href="#" data-cookie-config>Configurar cookies</a></li>
</ul>
</div>
</div>
<p class="copy wrap">© 2026 Granja Rentable.</p>
</footer>
{wa}
<script src="{raiz}js/config.js?v=20261110d"></script>
<script src="{raiz}js/catalogo.js"></script>
<script src="{raiz}js/app.js?v=20261110d"></script>
<script src="{raiz}js/site.js?v=20261120-idioma"></script>
<script defer src="{raiz}tienda/tienda.js?v={VERSION_BUSCADOR}"></script>
{f'<script defer src="{raiz}tienda/imagenes-respaldo.js?v=20261128-movil"></script>' if rel == "tienda/index.html" else ""}
</body>
</html>
'''
    destino = RAIZ / rel
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


def recortar(texto, limite=158):
    texto = re.sub(r"\s+", " ", texto).strip()
    if len(texto) <= limite:
        return texto
    return texto[:limite].rsplit(" ", 1)[0].rstrip(".,;") + "…"


def cuerpo_portada(productos, raiz):
    fotos_destacadas = {p.get("imagen") for p in productos if p["asin"] in PRIORITARIOS and p.get("imagen")}
    opciones = ['<option value="todas">Todas las categorías</option>']
    por_sec = defaultdict(list)
    for p in productos:
        por_sec[p["seccion_id"]].append(p)
    cats_orden = []
    for sid, titulo, cats in SECCIONES:
        vistos = []
        opciones_grupo = []
        for cat_csv in cats:
            grupo = [p for p in por_sec[sid] if p["categoria_csv"] == cat_csv]
            if not grupo:
                continue
            vistos.append((cat_csv, grupo))
            cat = nombre_cat(cat_csv)
            opciones_grupo.append(
                f'<option value="{esc(slugify(cat))}">{esc(cat)} ({len(grupo)})</option>'
            )
        if opciones_grupo:
            opciones_grupo.insert(0, f'<option value="familia-{esc(sid)}">Todo el grupo ({len(por_sec[sid])})</option>')
            opciones.append(f'<optgroup label="{esc(titulo)}">{"".join(opciones_grupo)}</optgroup>')
        cats_orden.append((sid, titulo, vistos))
    bloques = []
    for sid, titulo, grupos in cats_orden:
        if not grupos:
            continue
        partes = [f'<section class="t-seccion" id="{esc(sid)}" data-t-bloque>', f"<h2>{esc(titulo)}</h2>"]
        partes.append('<div class="t-grid">')
        for cat_csv, grupo in grupos:
            cat = nombre_cat(cat_csv)
            cslug = slugify(cat)
            cards = [tarjeta(p, raiz, "h3", movil=p.get("imagen") in fotos_destacadas) for p in grupo]
            # Conserva los enlaces antiguos a una categoría, sobre su primera ficha.
            cards[0] = cards[0].replace('class="t-card"', f'class="t-card" id="c-{esc(cslug)}"', 1)
            partes.extend(cards)
        partes.append('</div>')
        partes.append("</section>")
        bloques.append("\n".join(partes))
    familias = "".join(
        f'<a href="{raiz}tienda/#{esc(sid)}"><strong>{esc(titulo)}</strong><span>{len(por_sec[sid])} referencias</span></a>'
        for sid, titulo, _cats in SECCIONES if por_sec[sid]
    )
    return f'''<p class="crumb"><a href="{raiz}index.html">Inicio</a> · Tienda</p>
<header class="t-hero">
<p class="kicker">Equipo para tu granja</p>
<h1>Elige el material que necesita tu lote</h1>
<p class="t-lead">Busca por tarea, compara las fichas y comprueba medidas y compatibilidad antes de comprar. La compra, el precio y el envío se consultan en Amazon.</p>
<p><a class="btn" href="{raiz}tienda/merchandising/">Ver merchandising de Granja Rentable →</a></p>
<form class="t-busqueda-rapida" role="search" action="{raiz}tienda/#amazon" method="get" aria-label="Encontrar productos en la tienda">
  <label for="t-rapida">¿Qué necesitas para tus aves?</label>
  <div class="t-rapida-fila"><input id="t-rapida" type="search" name="q" placeholder="Comedero, incubadora, bebedero…" maxlength="120" required autocomplete="off"><button class="btn gold" type="submit">Buscar entre {len(productos)} productos</button></div>
  <p>O ve directamente a <a href="#destacados">los 14 imprescindibles</a>, a <a href="#amazon">todo el catálogo</a> o a las <a href="{raiz}comparativas.html">comparativas para elegir bien</a>.</p>
</form>
<p class="t-aviso"><strong>{esc(AVISO)}</strong></p>
<p class="t-amazon-aviso"><strong>Importante para España y Latinoamérica:</strong> nuestros enlaces llevan a <strong>Amazon.com (Estados Unidos)</strong>, no a una tienda local. Solicitamos el idioma español cuando esté disponible. Comprueba que el vendedor envíe a tu país y revisa antes de pagar la moneda, el precio final, los posibles impuestos de importación, la garantía y la compatibilidad eléctrica si corresponde.</p>
<p class="t-catalogo-rapido"><a class="btn gold" href="{raiz}recomendados.html">Ver 7 artículos recomendados y 3 ebooks desde una página rápida →</a></p>
</header>
<nav class="t-rutas" aria-label="Familias de material">
{familias}
</nav>
{bloque_prioritarios(productos, raiz)}
<section id="amazon" aria-labelledby="amazon-titulo">
<h2 id="amazon-titulo">Encuentra y compara material</h2>
<p class="t-nota">{len(productos)} referencias con ficha. Las imágenes marcadas como ilustración no acreditan el aspecto ni los accesorios de la variante vendida.</p>
<form class="t-filtros" data-t-form role="search">
<div class="t-buscar">
<label class="t-buscar-etq" for="t-buscar">¿Qué necesitas?</label>
<input id="t-buscar" name="q" data-t-buscar type="search" maxlength="120" placeholder="Por ejemplo: nidal, bebedero o pollitos" autocomplete="off" aria-describedby="t-buscar-ayuda">
<p class="t-nota" id="t-buscar-ayuda">Admite varias palabras, marcas y ASIN. También «ponedero» o «nido» para buscar nidales.</p>
</div>
<div class="t-categoria"><label class="t-buscar-etq" for="t-categoria">Categoría</label>
<select id="t-categoria" name="cat" data-t-categoria>{"".join(opciones)}</select>
</div>
<div class="t-controles"><button type="submit" class="btn">Buscar</button><button type="button" class="btn sec" data-t-limpiar>Limpiar filtros</button></div>
<p class="t-cuenta" data-t-cuenta role="status" aria-live="polite" aria-atomic="true">{len(productos)} productos</p>
</form>
<div class="t-vacio" data-t-vacio hidden><h3>No encontramos esa combinación</h3><p>Prueba una palabra más general o cambia de categoría.</p><button type="button" class="btn sec" data-t-ampliar hidden>Buscar en toda la tienda</button></div>
{"".join(bloques)}
</section>
<aside class="t-ayuda"><h2>Primero resuelve la duda de manejo</h2><p>Antes de elegir equipo puedes consultar las <a href="{raiz}blog/">guías gratuitas</a> y las <a href="{raiz}calculadoras.html">calculadoras</a>. Si prefieres una guía en PDF, consulta el contenido y el precio de los <a href="{raiz}ebooks/">ebooks propios</a>.</p></aside>'''


def guia_pollitos(p, raiz):
    """Enlaza las guías de manejo desde la categoría y sus fichas."""
    if p.get("categoria_slug") != "kits-comederos-y-bebederos-de-pollitos":
        return ""
    return f'''<section class="t-bloque" data-guia-pollitos>
<h2>Antes de elegir el equipo de tus pollitos</h2>
<p>Comprueba el acceso al alimento y al agua, la estabilidad del montaje, el desmontaje para limpiar y el espacio que ocupará en la criadora. Confirma en el anuncio del vendedor la edad y el tamaño de aves indicados para el modelo.</p>
<ul>
<li><a href="{raiz}blog/criar-pollitos-30-dias.html">Cómo criar pollitos durante los primeros 30 días</a>: prepara el espacio de cría y los puntos de comida y agua.</li>
<li><a href="{raiz}blog/agua-gallinas-ponedoras-bebederos.html">Agua y bebederos, con apartado para pollitos</a>: comprueba el acceso, la limpieza y las pérdidas.</li>
<li><a href="{raiz}blog/pienso-iniciador-pollitos.html">Cómo elegir el pienso iniciador</a>: compara la etiqueta y el precio por kilogramo.</li>
</ul>
</section>'''


def orientacion_comederos(cat, raiz):
    """Orienta por necesidad antes del catálogo, solo en esta categoría."""
    if cat != "Comederos":
        return ""
    return f'''<section class="t-bloque" data-orientacion-comederos aria-labelledby="orientacion-comederos-titulo">
<h2 id="orientacion-comederos-titulo">Elige según tu lote y tu problema</h2>
<p>Empieza por lo que necesitas resolver. Las guías y el registro son gratuitos; puedes consultarlos antes de valorar un cambio de equipo.</p>
<nav aria-label="Guías para elegir comederos"><ul>
<li><strong>Crías pollitos:</strong> consulta <a href="{raiz}blog/criar-pollitos-30-dias.html">la guía de los primeros 30 días</a> antes de comparar modelos para adultas.</li>
<li><strong>Encuentras pienso en el suelo:</strong> sigue la <a href="{raiz}blog/reducir-desperdicio-pienso.html">guía para identificar y registrar las pérdidas</a>.</li>
<li><strong>Estás valorando un pedal:</strong> revisa los <a href="{raiz}tsr/tsr-comederos-antirratas.html">criterios de elección y adaptación</a> y la <a href="{raiz}comparativas/comparativa-comederos-pedal-antirratas.html">comparación de tres modelos</a>.</li>
<li><strong>Quieres comparar tu propio manejo:</strong> utiliza la <a href="{raiz}hoja-registro-puesta.html">hoja semanal gratuita de puesta y pienso</a>.</li>
</ul></nav>
<p id="comederos-buscar-ayuda">En el catálogo de abajo, busca por marca, modelo o formato. Si escribes varias palabras, se muestran los productos que coinciden con todas. Encontrar un producto no demuestra que sea adecuado para tu lote.</p>
</section>'''


def orientacion_seguridad(cat, raiz):
    """Conecta la necesidad de seguridad con criterios y mantenimiento."""
    criterios = {
        "Malla y vallas": ("Antes de elegir la malla", "Anota medidas, abertura, diámetro de alambre y soporte de fijación. Distingue una red de cubierta de una malla metálica para cerramientos; revisa el uso que declara cada ficha."),
        "Puertas automáticas y cierres": ("Antes de elegir el cierre", "Mide el paso y el espacio de montaje. En una puerta automática revisa alimentación, programación, apertura manual y mantenimiento según sus instrucciones. Automatizar no sustituye comprobar el cierre."),
        "Almacenaje de pienso": ("Antes de elegir el recipiente", "Calcula cuánto alimento guardas y mide el lugar disponible. Revisa cierre, material, acceso para limpieza y uso previsto. La capacidad nominal no demuestra por sí sola protección frente a roedores."),
    }
    if cat not in criterios:
        return ""
    titulo, texto = criterios[cat]
    conservacion = (f'<p>Para organizar el contenido y la rotación, consulta <a href="{raiz}blog/almacenar-pienso-gallinas.html">cómo conservar el pienso</a> y el <a href="{raiz}youtube/alimentacion.html">recorrido de alimentación</a>.</p>' if cat == "Almacenaje de pienso" else "")
    return f'''<section class="t-bloque" data-orientacion-seguridad aria-labelledby="seguridad-elegir-titulo">
<h2 id="seguridad-elegir-titulo">{esc(titulo)}</h2>
<p>{esc(texto)}</p>
{conservacion}
<p>Empieza por la <a href="{raiz}blog/corral-anti-depredadores.html">revisión de puerta, malla, suelo y techo del gallinero</a>. Anota el punto débil antes de valorar una compra.</p>
<p><a href="{raiz}lista.html">Organiza las revisiones en tu lista y calendario</a>. Si detectas una rotura, no esperes a la próxima revisión programada.</p>
<p>El catálogo reúne productos con funciones diferentes. Comprueba sus instrucciones y compatibilidad; la presencia en esta categoría no garantiza que un equipo resuelva tu problema.</p>
</section>'''


def orientacion_alimentacion(cat, raiz):
    """Ayuda a entrar al catálogo de pienso desde una guía y unas cuentas."""
    if cat != "Pienso":
        return ""
    return f'''<section class="t-bloque" data-orientacion-alimentacion aria-labelledby="pienso-elegir-titulo">
<h2 id="pienso-elegir-titulo">Revisa la etiqueta antes de comparar sacos</h2>
<p>Esta categoría incluye referencias de arranque y de puesta. No son alternativas intercambiables solo por aparecer en la misma lista. Comprueba destino e instrucciones de cada ficha y consulta el aviso veterinario de esta página cuando corresponda.</p>
<ol>
<li>Empieza por <a href="{raiz}blog/leer-etiqueta-pienso-aves.html">cómo leer la etiqueta del pienso</a>.</li>
<li>Con productos apropiados para tu caso, compara <a href="{raiz}calculadoras.html#sacos">precio por kilo</a>. Esta cuenta no evalúa la composición.</li>
<li>Revisa <a href="{raiz}blog/almacenar-pienso-gallinas.html">conservación y rotación del alimento</a> antes de elegir el tamaño del saco.</li>
</ol>
<p>Si vienes del canal, sigue el <a href="{raiz}youtube/alimentacion.html">recorrido de alimentación y cuentas</a>. La hoja de registro y las calculadoras son gratuitas.</p>
</section>'''


def cuerpo_categoria(cat, grupo, productos, raiz):
    otros = []
    for sid, _titulo, cats in SECCIONES:
        if sid != grupo[0]["seccion_id"]:
            continue
        for cat_csv in cats:
            nombre = nombre_cat(cat_csv)
            if nombre == cat:
                otros.append(f'<a class="t-chip" href="{raiz}tienda/c/{slugify(nombre)}/" aria-current="page">{esc(nombre)}</a>')
            elif any(p["categoria_csv"] == cat_csv for p in productos):
                otros.append(f'<a class="t-chip" href="{raiz}tienda/c/{slugify(nombre)}/">{esc(nombre)}</a>')
    cards = "\n".join(tarjeta(p, raiz, "h2") for p in grupo)
    ayuda_busqueda = ' aria-describedby="comederos-buscar-ayuda"' if cat == "Comederos" else ""
    acceso_catalogo = (f'<p><a class="btn" href="#catalogo-comederos">Ver los {len(grupo)} comederos</a></p>'
                       if cat == "Comederos" else "")
    inicio_catalogo = ('<section class="t-cat" id="catalogo-comederos" tabindex="-1" aria-label="Catálogo de comederos">'
                       if cat == "Comederos" else "")
    fin_catalogo = '</section>' if cat == "Comederos" else ""
    sin_resultados = '<div class="t-vacio" data-t-vacio hidden><p>Ningún producto de esta categoría coincide. Prueba una palabra más general o una marca.</p></div>'
    criterio_cat = CRITERIOS[cat]
    orientacion = '<section class="t-ayuda" aria-label="Antes de elegir"><h2>Qué comprobar antes de comprar</h2><ul>' + ''.join(f'<li>{esc(t)}</li>' for t in criterio_cat['comprobar']) + '</ul></section>'
    aviso_cat = f'<p class="t-vet">{esc(AVISO_VET)}</p>' if cat in VET_CATS or cat == "Pienso" else ""
    return f'''<p class="crumb"><a href="{raiz}index.html">Inicio</a> · <a href="{raiz}tienda/">Tienda</a> · {esc(cat)}</p>
<header class="t-hero">
<p class="kicker">Tienda</p>
<h1>{esc(cat)}</h1>
<p class="t-lead">{len(grupo)} productos. El precio se ve en Amazon.</p>
{acceso_catalogo}
<p class="t-aviso"><strong>{esc(AVISO)}</strong></p>
{aviso_cat}
<p><a class="btn sec" href="{raiz}tienda/">Ver toda la tienda</a> <a class="btn sec" href="{raiz}ebooks/">Ebooks a 3,00 USD</a></p>
<p><a href="#t-buscar">Ir al buscador de esta categoría ↓</a></p>
</header>
{guia_pollitos(grupo[0], raiz)}
{orientacion_comederos(cat, raiz)}
{orientacion_seguridad(cat, raiz)}
{orientacion_alimentacion(cat, raiz)}
{orientacion}
{inicio_catalogo}
<form class="t-filtros" data-t-form role="search">
<div class="t-buscar">
<label class="t-buscar-etq" for="t-buscar">Buscar en {esc(cat)}</label>
<input id="t-buscar" name="q" data-t-buscar type="search" maxlength="120" placeholder="Nombre o palabra clave" autocomplete="off"{ayuda_busqueda}>
</div>
<div class="t-chips" aria-label="Categorías de esta sección">
{"".join(otros)}
</div>
<div class="t-controles"><button type="submit" class="btn">Buscar</button><button class="btn sec" type="button" data-t-limpiar>Limpiar búsqueda</button></div>
<p class="t-cuenta" data-t-cuenta role="status" aria-live="polite" aria-atomic="true">{len(grupo)} productos</p>
</form>
{sin_resultados}
<div class="t-grid" data-t-bloque>
{cards}
</div>
{fin_catalogo}'''


def guia_bebederos(p, raiz):
    """Conserva el recorrido del piloto al regenerar sus tres fichas."""
    if p["asin"] not in {"B016AFYT4Q", "B07RB7GLJH", "B00P9EJLSO"}:
        return ""
    return f'''<section class="t-bloque" data-guia-bebederos>
<h2>Antes de elegir tu bebedero</h2>
<p>Revisa el suministro y la limpieza en la <a href="{raiz}blog/agua-gallinas-ponedoras-bebederos.html">guía de agua y bebederos para gallinas</a>.
Para contrastar formatos y capacidades, consulta la <a href="{raiz}comparativas/comparativa-bebederos-tetina-vs-colgante.html">comparativa de tetinas, copas y bebederos colgantes</a>.</p>
</section>'''


def guia_comederos(p, raiz):
    """Vuelve desde las tres fichas del recorrido a los criterios y el registro."""
    if p["asin"] not in {"B00TXW0UQK", "B00TXX20GW", "B07MQW8MQK"}:
        return ""
    return f'''<section class="t-bloque" data-guia-comederos>
<h2>Compara antes de elegir tu comedero</h2>
<p>Revisa el acceso al pedal, la adaptación y la limpieza en la <a href="{raiz}tsr/tsr-comederos-antirratas.html">guía para elegir un comedero de pedal</a>. Contrasta capacidades y límites en la <a href="{raiz}comparativas/comparativa-comederos-pedal-antirratas.html">comparativa de los tres modelos</a>.</p>
<p>Antes de atribuir un ahorro al equipo, sigue la <a href="{raiz}blog/reducir-desperdicio-pienso.html">guía para registrar el desperdicio</a> y anota tus datos en la <a href="{raiz}hoja-registro-puesta.html">hoja semanal gratuita</a>. Esta comparación es documental: no hemos probado físicamente el producto.</p>
</section>'''


def guia_puertas(p, raiz):
    """Conecta las dos fichas de la comparativa con el cierre completo."""
    if p["asin"] not in {"B07G9MPCKT", "B0CWXWX52L"}:
        return ""
    return f'''<section class="t-bloque" data-guia-puertas>
<h2>Antes de elegir la puerta</h2>
<p>Revisa el cierre manual, la malla y los huecos en la <a href="{raiz}blog/corral-anti-depredadores.html">guía del corral frente a depredadores</a>. Después contrasta la rutina, el montaje y la apertura de emergencia en la <a href="{raiz}comparativas/puertas.html">comparativa de puerta manual y automática</a>.</p>
<p>La ficha ayuda a identificar el equipo; confirma las medidas, la fuente de energía y las instrucciones de la versión que ofrece el vendedor antes de comprar.</p>
</section>'''


def guia_nidales(p, raiz):
    """Conecta la ficha enlazada por la comparativa con las guías publicadas."""
    if p["asin"] != "B0DLTMQJ77":
        return ""
    return f'''<section class="t-bloque" data-guia-nidales>
<h2>Antes de elegir este nidal</h2>
<p>Calcula la cantidad y revisa la colocación en la <a href="{raiz}blog/cuantos-nidales-para-gallinas.html">guía de nidales para gallinas</a>. Después compara el acceso y la recogida en la <a href="{raiz}comparativas/nidales.html">comparativa de nidal tradicional y nidal con bandeja</a>.</p>
<p>Si intentas evitar huevos dañados, revisa primero <a href="{raiz}blog/problemas-gallinero-picaje-huevos-rotos-humedad.html#apartado-2-huevos-rotos-dentro-del-nidal">dónde se rompen y las posibles causas</a>. Cambiar el equipo no corrige una cáscara débil.</p>
</section>'''


def cuerpo_producto(p, vecinos, raiz):
    cat_href = f"{raiz}tienda/c/{p['categoria_slug']}/"
    relacionados = "\n".join(
        f'<li><a href="{raiz}tienda/p/{v["slug"]}/">{esc(v["titulo"])}</a></li>' for v in vecinos
    )
    extra = f'''<section class="t-bloque"><h2>También en {esc(p["categoria"])}</h2>
<ul class="t-relacionados">{relacionados}</ul></section>''' if relacionados else ""
    aviso = f'<p class="t-vet">{esc(AVISO_VET)}</p>' if p.get("aviso_vet") else ""
    titulo_que = "Qué es" if p["vet"] else "Qué es y para qué sirve"
    foto = figura_imagen(p, raiz)
    foto = f"{foto}\n" if foto else ""
    return f'''<p class="crumb"><a href="{raiz}index.html">Inicio</a> · <a href="{raiz}tienda/">Tienda</a> · <a href="{cat_href}">{esc(p["categoria"])}</a> · {esc(p["titulo"])}</p>
<article class="t-ficha">
<p class="kicker">{esc(p["categoria"])}</p>
<h1>{esc(p["titulo"])}</h1>
{foto}<div class="t-marca"><span>{esc(p["categoria"])}</span></div>
{aviso}
{seccion_texto("data-explicacion", titulo_que, p["explicacion"])}
{seccion_texto("data-recomendacion", "Por qué lo recomendamos", p["recomendacion"])}
{html_descripcion_larga(p.get("descripcion_larga"))}
{guia_bebederos(p, raiz)}
{guia_comederos(p, raiz)}
{guia_puertas(p, raiz)}
{guia_nidales(p, raiz)}
{guia_pollitos(p, raiz)}
<section class="t-compra">
<p class="t-aviso"><strong>{esc(AVISO)}</strong></p>
{botones_amazon(p)}
</section>
<p><a href="{cat_href}">Más productos de {esc(p["categoria"])}</a></p>
<p><a href="{raiz}ebooks/">Ebooks de Granja Rentable, a 3,00 USD</a>. Esos sí se pagan en esta web.</p>
{extra}
</article>'''


def meta_producto(p):
    return recortar(" ".join(p["explicacion"][:2]) + " Precio en Amazon, no en esta web.")


def pagina_movida(rel, href, texto):
    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tienda | Granja Rentable</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITIO}{href}">
<meta http-equiv="refresh" content="0;url={href}">
</head>
<body>
<p>Esta página se ha movido a <a href="{href}">{esc(texto)}</a>.</p>
</body>
</html>
'''
    destino = RAIZ / rel
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


def pagina_redirect_tienda():
    """/tienda.html es el duplicado antiguo. Manda a /tienda/ o, si el ancla era un ebook, a /ebooks/."""
    html = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.ico">
<title>Tienda · Granja Rentable</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://granjarentable.com/tienda/">
<script>
(function () {
  var q = location.search;
  var h = location.hash;
  var ids = {"#ebooks":"","#pienso-hacer":"#pienso-hacer","#pienso-elegir":"#pienso-elegir","#guia-empezar":"#guia-empezar","#alimenta-ponedoras":"#alimenta-ponedoras","#gallinas":"#gallinas"};
  var pago = /(?:^|[?&])stripe_(?:session|cancelado)=/.test(q);
  if (pago || Object.prototype.hasOwnProperty.call(ids, h)) location.replace("/ebooks/" + q + (ids[h] || ""));
  else location.replace("/tienda/" + q + h);
})();
</script>
<meta http-equiv="refresh" content="0;url=/tienda/">
</head>
<body>
<p>La tienda está en <a href="/tienda/">/tienda/</a>. Los ebooks, en <a href="/ebooks/">/ebooks/</a>.</p>
</body>
</html>
"""
    (RAIZ / "tienda.html").write_text(html, encoding="utf-8")


def escribir(productos):
    viejos = {}
    ruta_cat = RAIZ / "tienda" / "catalogo.json"
    if ruta_cat.is_file():
        datos_previos = json.loads(ruta_cat.read_text(encoding="utf-8"))
        viejos = {item["asin"]: item["slug"] for item in datos_previos}
    viejo = RAIZ / "tienda" / "p"
    if viejo.exists():
        shutil.rmtree(viejo)
    por_cat = defaultdict(list)
    for p in productos:
        por_cat[p["categoria"]].append(p)
    visual = []
    for _sid, _titulo, cats in SECCIONES:
        for cat_csv in cats:
            visual.extend(p for p in productos if p["categoria_csv"] == cat_csv)
    portada = cuerpo_portada(visual, "../")
    titulo = "Tienda de avicultura | Granja Rentable"
    descripcion = recortar(
        "Explora material para gallinas y pollos: bebederos, comederos, incubación y gallineros. Guías para elegir y enlaces a Amazon, donde se compra."
    )
    canon = f"{SITIO}/tienda/"
    datos = [
        migas([("Inicio", SITIO + "/"), ("Tienda", canon)]),
        lista("Tienda de Granja Rentable", visual),
    ]
    pagina("tienda/index.html", titulo, descripcion, canon, portada, datos, con_stripe=False)
    pagina_redirect_tienda()
    for cat, grupo in por_cat.items():
        cslug = grupo[0]["categoria_slug"]
        curl = f"{SITIO}/tienda/c/{cslug}/"
        ctitulo = f"{cat} | Tienda | Granja Rentable"
        cdesc = recortar(
            f"{cat}: {len(grupo)} productos de avicultura enlazados a Amazon. "
            "El precio se ve en Amazon, no en esta web."
        )
        if cat == "Comederos":
            ctitulo = "Comederos para gallinas: cómo elegir | Granja Rentable"
            cdesc = "Compara comederos para gallinas según tu lote: guías de pollitos, desperdicio y pedal, fichas de equipo y registro gratuito de pienso."
        datos_c = [
            migas([("Inicio", SITIO + "/"), ("Tienda", canon), (cat, curl)]),
            lista(cat, grupo),
        ]
        pagina(
            f"tienda/c/{cslug}/index.html", ctitulo, cdesc, curl,
            cuerpo_categoria(cat, grupo, productos, "../../../"), datos_c,
        )
    for p in productos:
        purl = f"{SITIO}/tienda/p/{p['slug']}/"
        vecinos = [v for v in por_cat[p["categoria"]] if v["asin"] != p["asin"]][:4]
        datos_p = [migas([
            ("Inicio", SITIO + "/"),
            ("Tienda", canon),
            (p["categoria"], f"{SITIO}/tienda/c/{p['categoria_slug']}/"),
            (p["titulo"], purl),
        ])]
        pagina(
            f"tienda/p/{p['slug']}/index.html",
            f"{p['titulo']} | Tienda | Granja Rentable",
            meta_producto(p),
            purl,
            cuerpo_producto(p, vecinos, "../../../"),
            datos_p,
        )
    por_asin = {p["asin"]: p for p in productos}
    for asin, slug_viejo in viejos.items():
        if asin in EXCLUIR:
            queda = EXCLUIR[asin]
            if queda in por_asin:
                href = f"/tienda/p/{por_asin[queda]['slug']}/"
                texto = por_asin[queda]["titulo"]
                if slug_viejo == por_asin[queda]["slug"]:
                    continue
            else:
                href = "/tienda/"
                texto = "la tienda"
            pagina_movida(f"tienda/p/{slug_viejo}/index.html", href, texto)
        elif asin in por_asin and slug_viejo != por_asin[asin]["slug"]:
            pagina_movida(
                f"tienda/p/{slug_viejo}/index.html",
                f"/tienda/p/{por_asin[asin]['slug']}/",
                por_asin[asin]["titulo"],
            )
    for origen, destino in FUSION.items():
        slug_viejo = slugify(nombre_cat(origen))
        slug_nuevo = slugify(nombre_cat(destino))
        if slug_viejo != slug_nuevo:
            pagina_movida(
                f"tienda/c/{slug_viejo}/index.html",
                f"/tienda/c/{slug_nuevo}/",
                nombre_cat(destino),
            )
    for slug_viejo, href in REDIR_FIJAS.items():
        if f"tienda/p/{slug_viejo}/" == href:
            continue
        pagina_movida(f"tienda/p/{slug_viejo}/index.html", href, "la ficha nueva")
    # Conservar fichas sin compra habilitada, sin incluirlas en catálogo ni sitemap.
    for plantilla in (Path(__file__).parent / "pendientes-ventas").glob("*.html"):
        destino = RAIZ / "tienda" / "p" / plantilla.stem / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(plantilla.read_text(encoding="utf-8"), encoding="utf-8")
    (RAIZ / "tienda" / "producto.html").write_text(
        """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tienda | Granja Rentable</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://granjarentable.com/tienda/">
<meta http-equiv="refresh" content="0;url=/tienda/">
</head>
<body>
<p>La tienda está en <a href="/tienda/">/tienda/</a>.</p>
</body>
</html>
""",
        encoding="utf-8",
    )
    publico = []
    for p in productos:
        item = {
            "asin": p["asin"],
            "slug": p["slug"],
            "titulo": p["titulo"],
            "categoria": p["categoria"],
            "categoria_slug": p["categoria_slug"],
            "seccion": p["seccion"],
            "descripcion_larga": p.get("descripcion_larga") or "",
            "url_afiliado": p["url"],
            "explicacion": p["explicacion"],
            "recomendacion": p["recomendacion"],
            "claves": sorted(set(p["claves"].split())),
            "encaje": p["encaje"],
            "comprobar_compra": p["comprobar_compra"],
            "consejos_uso": p["consejos_uso"],
        }
        if p.get("imagen"):
            item["imagen"] = p["imagen"]
        publico.append(item)
    (RAIZ / "tienda" / "catalogo.json").write_text(
        json.dumps(publico, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    urls = [canon]
    for cat, grupo in sorted(por_cat.items(), key=lambda kv: kv[0]):
        urls.append(f"{SITIO}/tienda/c/{grupo[0]['categoria_slug']}/")
    for p in sorted(productos, key=lambda x: x["slug"]):
        urls.append(f"{SITIO}/tienda/p/{p['slug']}/")
    ruta = RAIZ / "sitemap.xml"
    texto = ruta.read_text(encoding="utf-8")
    bloque_sm = "<!-- tienda-afiliados:inicio -->\n" + "\n".join(
        f"<url><loc>{u}</loc><lastmod>2026-11-14</lastmod></url>" for u in urls
    ) + "\n<!-- tienda-afiliados:fin -->"
    if "<!-- tienda-afiliados:inicio -->" in texto:
        texto = re.sub(
            r"<!-- tienda-afiliados:inicio -->.*?<!-- tienda-afiliados:fin -->",
            bloque_sm, texto, count=1, flags=re.S)
    else:
        texto = texto.replace("</urlset>", bloque_sm + "\n</urlset>")
    ruta.write_text(texto, encoding="utf-8")
    return urls


def comprobar(productos, urls, precios_decimales):
    errores = []
    paginas = [RAIZ / "tienda.html", RAIZ / "tienda" / "index.html"]
    paginas += list((RAIZ / "tienda" / "c").glob("*/index.html"))
    paginas += list((RAIZ / "tienda" / "p").glob("*/index.html"))
    asins = {p["asin"] for p in productos}
    vistos = set()
    for archivo in paginas:
        html = archivo.read_text(encoding="utf-8")
        rel = archivo.relative_to(RAIZ).as_posix()
        if "aggregateRating" in html or "adsterra" in html.lower() or "adsense" in html.lower():
            errores.append(f"{rel}: schema o anuncio no permitido")
        if re.search(r"trustap|aliexpress", html, re.I) or "carrito.js" in html:
            errores.append(f"{rel}: queda rastro de la tienda física")
        for precio in precios_decimales:
            if precio and precio in html:
                errores.append(f"{rel}: aparece el precio {precio}")
        for bloque_ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html):
            datos = json.loads(bloque_ld)

            def walk(o):
                if isinstance(o, dict):
                    for k, v in o.items():
                        if k.lower() in {"aggregaterating", "offers", "price", "pricecurrency"}:
                            errores.append(f"{rel}: schema con {k}")
                        walk(v)
                elif isinstance(o, list):
                    for item in o:
                        walk(item)
            walk(datos)
        if 'content="noindex' in html:
            pendiente = Path(__file__).parent / "pendientes-ventas" / (archivo.parent.name + ".html")
            if pendiente.is_file() and rel == "tienda/p/" + archivo.parent.name + "/index.html":
                if 'rel="canonical"' not in html or 'http-equiv="refresh"' in html or "amazon.com/dp/" in html:
                    errores.append(f"{rel}: ficha pendiente no debe redirigir ni permitir compra")
                continue
            if 'rel="canonical"' not in html or 'http-equiv="refresh"' not in html:
                errores.append(f"{rel}: la redirección no tiene canónica")
            continue
        if 'content="index,follow"' not in html:
            errores.append(f"{rel}: no es indexable")
        if "Como afiliado de Amazon, Granja Rentable gana comisiones por compras que cumplan los requisitos" not in html:
            errores.append(f"{rel}: falta el aviso de afiliado")
        baja = html.lower()
        for frase in (
            "antes de publicar", "conviene revisar", "cambió de vendedor",
            "sin afirmar un resultado", "como indica el nombre",
            "el nombre lo describe", "en la granja se usa para",
            "no se paga en esta web",
        ):
            if frase in baja:
                errores.append(f"{rel}: texto prohibido «{frase}»")
        if "<p>UU.</p>" in html or "<p>según la ficha.</p>" in html:
            errores.append(f"{rel}: párrafo cortado")
        for tag in re.findall(r"<a\b[^>]*>", html):
            hm = re.search(r'href="([^"]*)"', tag)
            if not hm:
                continue
            href = hm.group(1)
            if href.startswith(("http://", "https://", "mailto:", "tel:")):
                if "amazon." in href:
                    if "amazon.com" not in href or "tag=granjarentabl-20" not in href:
                        errores.append(f"{rel}: Amazon sin tag {href}")
                    if "/product-reviews/" in href:
                        errores.append(f"{rel}: destino de reseñas heredado")
                    if 'rel="sponsored nofollow noopener"' not in tag or 'target="_blank"' not in tag:
                        errores.append(f"{rel}: rel o target incorrecto")
                    m_asin = re.search(r"/dp/([A-Z0-9]{10})", href)
                    if m_asin:
                        vistos.add(m_asin.group(1))
                continue
            enlace = urlsplit(href)
            base, ancla = enlace.path, enlace.fragment
            if enlace.scheme in {"mailto", "tel", "javascript"}:
                continue
            if not base:
                destino = archivo
            elif base.startswith("/"):
                destino = RAIZ / base.lstrip("/")
            else:
                destino = (archivo.parent / base).resolve()
            if destino.is_dir():
                destino = destino / "index.html"
            if not destino.is_file():
                errores.append(f"{rel}: enlace roto {href}")
                continue
            if ancla and f'id="{ancla}"' not in destino.read_text(encoding="utf-8"):
                errores.append(f"{rel}: ancla rota {href}")
        if "/tienda/p/" in rel:
            def nfrases(atributo):
                coincidencias = re.findall(
                    rf'<section class="t-bloque" {atributo}>([\s\S]*?)</section>', html)
                if not coincidencias:
                    return 0
                return len(coincidencias[0].split("<p>")) - 1
            nexp, nrec = nfrases("data-explicacion"), nfrases("data-recomendacion")
            if nexp > 4 or nrec > 4:
                errores.append(f"{rel}: frases {nexp}/{nrec}")
            if "<h1>" not in html or 'rel="canonical"' not in html or "og:title" not in html:
                errores.append(f"{rel}: falta SEO")
            if "Ver precio en Amazon" not in html:
                errores.append(f"{rel}: falta un botón de Amazon")
            if "t-sello" in html or "sello-recomendado-granja-rentable" in html:
                errores.append(f"{rel}: el sello no puede publicarse en esta rama")
            slug = rel.split("/")[2] if rel.startswith("tienda/p/") else ""
            producto = next((p for p in productos if p["slug"] == slug), None)
            tiene = bool(producto and (producto.get("descripcion_larga") or "").strip())
            pintada = "data-descripcion-larga" in html
            if tiene != pintada:
                errores.append(f"{rel}: la descripción larga no coincide con el catálogo")
            if f'href="{ "../../../ebooks/" }"' not in html and 'href="../../../ebooks/"' not in html:
                errores.append(f"{rel}: falta el enlace a ebooks")
    if vistos != asins:
        errores.append(f"ASINs enlazados {len(vistos)} frente a {len(asins)}")
    sitemap = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
    for url in urls:
        if f"<loc>{url}</loc>" not in sitemap:
            errores.append(f"Falta en el sitemap: {url}")
    if "tienda.html" in sitemap.split("tienda-afiliados:inicio")[-1].split("tienda-afiliados:fin")[0]:
        errores.append("tienda.html no debe estar en el sitemap")
    catalogo = json.loads((RAIZ / "tienda" / "catalogo.json").read_text(encoding="utf-8"))
    bruto = json.dumps(catalogo, ensure_ascii=False)
    if "precio_usd" in bruto or re.search(r"\$\s*\d", bruto):
        errores.append("El catálogo público lleva un precio")
    if any("descripcion_larga" not in item for item in catalogo):
        errores.append("Al catálogo le falta descripcion_larga")
    if any(clave in item for item in catalogo for clave in ("estrellas", "resenas", "valoracion_fecha")):
        errores.append("El catálogo público todavía lleva valoraciones")
    cita = re.compile(r"valorad|valoraci|estrella|★|ratingValue|Muy valorado", re.I)
    resen = re.compile(r"reseñ", re.I)
    rutas = [p for p in (RAIZ / "tienda").rglob("*") if p.suffix.lower() in {".html", ".css", ".js", ".json"}]
    rutas.append(RAIZ / "tienda.html")
    for ruta in rutas:
        texto = ruta.read_text(encoding="utf-8")
        if "t-sello" in texto or "sello-recomendado-granja-rentable" in texto:
            errores.append(f"El sello no puede publicarse en {ruta.relative_to(RAIZ)}")
        if cita.search(texto) or resen.search(texto):
            errores.append(f"Queda una valoración en {ruta.relative_to(RAIZ)}")
    muestra = html_descripcion_larga("## Qué incluye\n\nUna frase.\n\n### Detalle\n\nOtra.")
    if "<h2>Qué incluye</h2>" not in muestra or "<h3>Detalle</h3>" not in muestra or "<p>Una frase.</p>" not in muestra:
        errores.append("La descripción larga no pinta los subtítulos")
    if html_descripcion_larga("") or html_descripcion_larga("  \n"):
        errores.append("Una descripción vacía no debería pintar nada")
    return errores


def main():
    filas, excluidos, _por_cat = cargar()
    with (Path(__file__).resolve().parent / "catalogo-origen.csv").open(newline="", encoding="utf-8") as fh:
        origen = list(csv.DictReader(fh))
    precios = sorted({(f.get("precio_usd") or "").strip() for f in origen if "." in (f.get("precio_usd") or "")})
    productos = armar(filas)
    urls = escribir(productos)
    errores = comprobar(productos, urls, precios)
    escritos = [p for p in productos if p["origen"] == "escrito"]
    ampliados = [p for p in productos if p["origen"] == "catalogo+frase"]
    cats = sorted({p["categoria"] for p in productos})
    informe = {
        "productos_csv": len(origen),
        "productos_mostrados": len(productos),
        "categorias_mostradas": len(cats),
        "categorias": cats,
        "excluidos": excluidos,
        "mostrados_42": [p["asin"] for p in productos if p["unico_42"]],
        "textos_escritos": [
            {"asin": p["asin"], "titulo": p["titulo"], "explicacion": p["explicacion"], "recomendacion": p["recomendacion"]}
            for p in escritos
        ],
        "frases_anadidas": len(ampliados),
        "secciones": [titulo for _sid, titulo, _cats in SECCIONES],
    }
    (Path(__file__).resolve().parent / "informe.json").write_text(
        json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Productos {len(productos)} en {len(cats)} categorías. Excluidos: {len(excluidos)}. Textos escritos: {len(escritos)}. Frases añadidas: {len(ampliados)}.")
    if errores:
        print("\n".join(errores[:40]), file=sys.stderr)
        print(f"{len(errores)} errores", file=sys.stderr)
        return 1
    from retirar_blu_kote import retirar_blu_kote
    retirar_blu_kote(RAIZ)
    print("Comprobación interna: enlaces, tag y schema correctos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
