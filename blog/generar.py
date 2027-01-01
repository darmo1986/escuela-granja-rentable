#!/usr/bin/env python3
"""Genera el HTML de Artículos y escribe el menú desde blog/plantillas/.

No publica borradores ni un post sin foto. Si un Markdown está mal, sale
con error y no toca ningún HTML. La Action no guarda esa salida en main:
compila _site/ y publica solo eso.

Los textos viven en _articulos/. Esa carpeta empieza por _ y Jekyll no la
copia. El generador tampoco escribe ahí, ni en blog/plantillas/, ni en
blog/pruebas/. Si existe .nojekyll, se niega a correr.
"""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from datetime import date
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

try:
    from sin_tienda import limpiar as limpiar_tienda, retirada
except ModuleNotFoundError:  # importación como blog.generar en pruebas
    from blog.sin_tienda import limpiar as limpiar_tienda, retirada
try:
    from aplicar_pwa import aplicar_pwa
    from iconos_pwa import escribir_iconos
except ModuleNotFoundError:  # importación como blog.generar en pruebas
    from blog.aplicar_pwa import aplicar_pwa
    from blog.iconos_pwa import escribir_iconos

SITIO = "https://granjarentable.com"
AUTOR = "Juan Pablo González García"
EDITOR = "Granja Rentable"
LOGO = SITIO + "/img/logo.jpg"
OG_PREDETERMINADA = SITIO + "/img/og-default.jpg"
OG_PREDETERMINADA_ALT = "Gallinas en un gallinero de Granja Rentable"
POR_PAGINA = 12
MINIMO_CATEGORIA = 3
# Las categorías requieren el mínimo de artículos antes de indexarse.
CATEGORIAS_NOINDEX = set()
ANCHO_FOTO = 1200
ALTO_FOTO = 675
ANCHO_OG = 1200
ALTO_OG = 630
MARCA_PAGINA = "<!-- pagina-generada: blog -->"
FIN_FAQ = "<!-- fin-faq -->"

BLOQUE_COMUNIDAD = (
    '<section class="gr-comunidad" style="background:#14532d;color:#fff;border-radius:14px;'
    'padding:26px 22px;margin:26px auto;max-width:900px;text-align:center">'
    '<h2 style="margin:0 0 8px;color:#fff">Comunidad Granja Rentable en Facebook</h2>'
    '<p style="margin:0 auto 16px;max-width:640px">Pregunta tus dudas, enseña tus aves y '
    'aprende de otros avicultores. Cada noche publicamos las novedades del día: noticias, '
    'vídeos nuevos y recursos gratis de la web.</p>'
    '<a href="https://www.facebook.com/groups/1250470537867413/" '
    'style="display:inline-block;background:#facc15;color:#14532d;font-weight:700;'
    'padding:12px 26px;border-radius:999px;text-decoration:none">Unirme al grupo</a>'
    '</section>'
)



CLAVES = {
    "titulo", "titulo_seo", "descripcion", "respuesta", "categoria", "fecha", "leccion",
    "producto", "imagen", "imagen_alt", "imagen_credito", "imagen_og", "video", "video_titulo", "red",
    "fuentes", "borrador", "guia", "actualizado", "relacionados", "autor",
    "noindex", "sin_promociones", "especies", "temas", "nivel",
}
CATEGORIAS = (
    ("ponedoras", "Gallinas ponedoras", "gallinas-ponedoras", "empezar"),
    ("engorde", "Pollos de engorde", "pollos-de-engorde", "espacio"),
    ("incubacion", "Incubación", "incubacion", "incubadora"),
    ("salud", "Salud", "salud", "espacio"),
    ("alimentacion", "Alimentación", "alimentacion", "empezar"),
    ("negocios", "Negocios con gallinas", "negocios-con-gallinas", "empezar"),
    ("codornices", "Cuidados de codornices", "cuidados-codornices", "empezar"),
    ("gallos", "Gallos: cuidados y manejo", "gallos", "empezar"),
)
CATS = {c[0]: {"nombre": c[1], "slug": c[2], "guia": c[3]} for c in CATEGORIAS}
SLUGS_CAT = {c[2] for c in CATEGORIAS}
DESCRIPCIONES_CATEGORIA = {
    "ponedoras": (
        "Guías sobre razas de gallinas ponedoras, puesta y manejo del gallinero. "
        "También puedes comparar gallinas y patos ponedores."
    ),
    "engorde": (
        "Consulta el peso y el consumo semanal de los pollos de engorde. "
        "También encontrarás guías sobre la cría de pavos, patos y gansos."
    ),
    "alimentacion": (
        "Guías de alimentación para pollitos y gallinas ponedoras. "
        "Cómo elegir el pienso iniciador, escoger un comedero y limpiar los bebederos."
    ),
    "codornices": (
        "Cuidados de codornices desde la cría hasta la puesta. "
        "Cómo distinguir machos y hembras, elegir el alojamiento y alimentar al lote en cada etapa."
    ),
    "gallos": (
        "Por qué canta el gallo y cómo planificar su alojamiento. "
        "Guías sobre la convivencia de dos gallos y la elección de un gallo reproductor."
    ),
    "incubacion": (
        "Compara la incubación con gallina clueca y con incubadora. "
        "Consulta las guías de ovoscopia, volteo de huevos y preparación de la eclosión."
    ),
    "salud": (
        "Guías de salud avícola y bioseguridad. "
        "Cómo limpiar y ventilar el alojamiento de las aves, qué señales observar y cuándo consultar al veterinario."
    ),
    "negocios": (
        "Costes de montar una granja de gallinas, venta de huevos y margen por docena. "
        "También hay artículos sobre conejos, gansos y avestruces."
    ),
}
ESPECIES = {
    "pollos": "Pollos", "gallinas": "Gallinas", "codornices": "Codornices",
    "patos": "Patos", "pavos": "Pavos", "general": "Avicultura general",
}
TEMAS = {
    "empezar": "Primeros pasos", "alimentacion": "Alimentación", "incubacion": "Incubación",
    "salud": "Salud", "instalaciones": "Instalaciones", "manejo": "Manejo",
    "negocio-profesional": "Negocio profesional", "normativa": "Normativa",
    "material": "Material y equipos", "calculadoras": "Calculadoras", "razas-huevos": "Razas y huevos",
}
NIVELES = {
    "inicio": "Inicio", "pequena": "Pequeña explotación", "mediana": "Mediana explotación",
    "grande-profesional": "Gran explotación", "todos": "Para cualquier escala",
}
GUIAS = {
    "empezar": (
        "guia-empezar.html",
        "Carne, huevos o genética",
        "Compara la producción de huevos, pollos de engorde y reproducción. Elige una actividad y prepara tu presupuesto antes de comprar aves.",
    ),
    "espacio": (
        "guia-espacio.html",
        "Espacio por ave",
        "Organiza el alojamiento según las aves y el sistema de cría. Consulta la guía y usa la calculadora para planificar tu espacio.",
    ),
    "incubadora": (
        "guia-incubadora.html",
        "Incubadora y días",
        "Consulta los plazos de incubación de cada especie y qué preparar antes de cargar los huevos. Los días son orientativos y no garantizan nacimientos.",
    ),
}
MESES = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)
# Sin exigir el punto: «eBay» y «campid» también cuentan.
# Amazon SÍ se permite: tienda de afiliados de Granja Rentable (decisión de pablo, 5-nov-2026).
PROHIBIDO = re.compile(
    r"(?<![a-z0-9])(?:ebay|campid)(?![a-z0-9])"
    r"|mercadolibre|mercadolivre|mercado\s+libre|mercado\s+livre",
    re.I,
)
VOCABULARIO = re.compile(r"pollos?\s+de\s+carne|broilers?", re.I)
RESERVADOS = SLUGS_CAT | {"index", "pagina"}
CARPETA_POSTS = "_articulos"
CARPETA_NOTICIAS = "_noticias"
MAX_TITULO = 60
MAX_DESCRIPCION = 150
SUFIJO_TITULO = " | Granja Rentable"
# El tope de 60 sigue valiendo para el resto. Este título lo aprobó el editor.
TITULO_MAX_EXTRA = {
    "agua-gallinas-ponedoras-bebederos": 100,
    "cuanto-cuesta-producir-docena-huevos": 70,
    "problemas-gallinero-picaje-huevos-rotos-humedad": 90,
    "por-que-no-nacen-errores-incubacion": 75,
    "gallinero-casero-medidas-plano-errores": 75,
}
VERSION_ACTIVOS = "20261218-acceso"
VERSION_BLOG_CSS = "20261221-imagenes-inline"
VERSION_ESTILO = "20261220-menu-movil"
VERSION_PUBLICIDAD = "20261116-discreto"
VERSION_BANNERS = "20261130-muestras"
VERSION_PORTADA = "20261117-franja"
VERSION_CSS_PORTADA = "20261217-lectura"
# Las páginas de Premium (#17) hablan por Messenger. El generador no les vuelve a poner WhatsApp.
# premium.html conserva WhatsApp (menú, pie y botón flotante): decisión de Pablo, 9 nov 2026.
SIN_WHATSAPP = {"condiciones-premium.html"}
CLAVES_HERRAMIENTAS = {"calculadora", "calculadoras", "hoja-puesta", "app", "juegos", "descargas"}
GRUPOS_NAV = {
    "herramientas": CLAVES_HERRAMIENTAS,
    "guias": {"guias", "articulos", "curso", "recursos-video", "enfermedades"},
    "razas": {"razas", "pollos", "criaderos", "test-razas"},
    "contacto": {"contacto"},
}


class Fallo(Exception):
    pass


def esc(texto):
    return (str(texto)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("@@", "&#64;&#64;"))


def raiz_de(rel):
    return "../" * rel.count("/")


def clave_nav(rel):
    rel = rel.replace("\\", "/")
    if rel.startswith("blog/"):
        return "articulos"
    if rel.startswith("noticias/"):
        return "noticias"
    if rel.startswith(("normativa-avicola/", "granja-avicola-escalas/", "material-profesional/",
                       "datos-del-lote/", "zona-academica-avicola/")):
        return "guias"
    base = rel.split("/")[-1]
    carpeta = rel.split("/")[0] if "/" in rel else ""
    if rel == "tienda/merchandising/index.html":
        return "merchandising"
    if rel == "comparativas.html" or carpeta == "comparativas":
        return "comparativas"
    if rel == "criaderos.html":
        return "criaderos"
    if carpeta == "app-gallinas":
        return "gestion-gallinas"
    if rel.startswith("app-codornices/huevos/"):
        return "codornices-huevos"
    if rel.startswith("app-codornices/carne/"):
        return "codornices-carne"
    if carpeta in ("producto", "tienda") or base == "tienda.html":
        return "tienda"
    if carpeta == "lecciones" or base in ("curso.html", "examen-final.html", "leccion.html"):
        return "curso"
    if rel in ("index.html",):
        return "inicio"
    if base == "razas.html" or carpeta == "razas":
        return "razas"
    if base == "pollos-engorde.html" or carpeta == "pollos":
        return "pollos"
    if base == "test-razas.html":
        return "test-razas"
    if rel.startswith("descargas/"):
        return "descargas"
    if base == "calculadora.html":
        return "calculadora"
    if base == "calculadoras.html":
        return "calculadoras"
    if base == "hoja-registro-puesta.html":
        return "hoja-puesta"
    if base == "guias.html":
        return "guias"
    if rel == "youtube/index.html":
        return "recursos-video"
    if base == "contacto.html":
        return "contacto"
    if base == "enfermedades.html" or carpeta == "enfermedades":
        return "enfermedades"
    if base == "juegos.html":
        return "juegos"
    if base == "app.html":
        return "app"
    if base == "afiliados.html":
        return "afiliados"
    if base == "registro.html":
        return "registro"
    if carpeta == "ebooks" or base == "ebooks.html":
        return "ebooks"
    return None


def medida_webp(ruta):
    data = Path(ruta).read_bytes()
    if len(data) < 16 or data[0:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None
    i = 12
    while i + 8 <= len(data):
        tag = data[i:i + 4]
        size = int.from_bytes(data[i + 4:i + 8], "little")
        payload = data[i + 8:i + 8 + size]
        if tag == b"VP8X" and len(payload) >= 10:
            ancho = 1 + int.from_bytes(payload[4:7], "little")
            alto = 1 + int.from_bytes(payload[7:10], "little")
            return ancho, alto
        if tag == b"VP8 " and len(payload) >= 10 and payload[3:6] == b"\x9d\x01\x2a":
            ancho = int.from_bytes(payload[6:8], "little") & 0x3FFF
            alto = int.from_bytes(payload[8:10], "little") & 0x3FFF
            return ancho, alto
        if tag == b"VP8L" and len(payload) >= 5 and payload[0] == 0x2F:
            bits = int.from_bytes(payload[1:5], "little")
            ancho = (bits & 0x3FFF) + 1
            alto = ((bits >> 14) & 0x3FFF) + 1
            return ancho, alto
        i += 8 + size + (size & 1)
    return None


def sin_comentario(valor):
    if valor.startswith('"') or valor.startswith("'"):
        return valor
    if "#" in valor:
        return valor.split("#", 1)[0].strip()
    return valor


def quitar_comillas(valor):
    valor = sin_comentario(valor).strip()
    if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
        cuerpo = valor[1:-1]
        return cuerpo.replace('\\"', '"').replace("\\'", "'").replace("\\n", "\n")
    return valor


def a_bool(valor, origen, clave):
    texto = str(valor).strip().lower()
    if texto in ("true", "si", "sí", "yes"):
        return True
    if texto in ("false", "no"):
        return False
    raise Fallo(f"{origen}: {clave} tiene que ser true o false.")


def a_fecha(valor, origen, clave):
    try:
        return date.fromisoformat(str(valor).strip())
    except ValueError as exc:
        raise Fallo(f"{origen}: {clave} tiene que ser AAAA-MM-DD.") from exc


def parsear_frontmatter(texto, origen):
    if texto.startswith("\ufeff"):
        texto = texto[1:]
    if not texto.startswith("---\n"):
        raise Fallo(f"{origen}: el archivo tiene que empezar con --- y los datos del post.")
    resto = texto[4:]
    fin = resto.find("\n---")
    if fin < 0:
        raise Fallo(f"{origen}: falta el --- que cierra los datos del post.")
    bloque = resto[:fin]
    cuerpo = resto[fin + 4:]
    if cuerpo.startswith("\n"):
        cuerpo = cuerpo[1:]
    datos = {}
    lineas = bloque.split("\n")
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        if not linea.strip() or linea.strip().startswith("#"):
            i += 1
            continue
        if linea[0] in " \t":
            raise Fallo(f"{origen}: hay una línea mal indentada en los datos: {linea.strip()[:80]}")
        if ":" not in linea:
            raise Fallo(f"{origen}: no entiendo esta línea de los datos: {linea.strip()[:80]}")
        clave, valor = linea.split(":", 1)
        clave = clave.strip()
        valor = valor.strip()
        if clave in datos:
            raise Fallo(f"{origen}: la clave {clave} está repetida.")
        if clave not in CLAVES:
            raise Fallo(f"{origen}: la clave «{clave}» no se usa. Revisa el README del blog.")
        if valor == "":
            items = []
            j = i + 1
            while j < len(lineas):
                siguiente = lineas[j]
                if not siguiente.strip() or siguiente.strip().startswith("#"):
                    j += 1
                    continue
                if siguiente.startswith("  - ") or siguiente.startswith("\t- "):
                    items.append(quitar_comillas(siguiente.strip()[2:]))
                    j += 1
                    continue
                break
            datos[clave] = items if items else ""
            i = j
            continue
        datos[clave] = quitar_comillas(valor)
        i += 1
    return datos, cuerpo


def texto_prohibido(texto):
    return bool(PROHIBIDO.search(str(texto)))


def marca_reservada(texto):
    return "@@" in str(texto)


def host_de(url):
    try:
        return (urlparse(url).hostname or "").lower().removeprefix("www.")
    except ValueError:
        return ""


def enlace_rechazado(url):
    bajo = url.lower()
    if "\\" in url or "@@" in url:
        return True
    if bajo.startswith(("javascript:", "data:", "//")):
        return True
    # http:host o https:host, sin las dos barras, no es una ruta del sitio.
    if re.match(r"^https?:(?!//)", bajo):
        return True
    return False


def marcar_enfasis(texto):
    """Negrita y cursiva dentro de un enlace. El resto de los artículos no las usa ahí."""
    partes = []
    pos = 0
    patron = re.compile(r"\*\*([^*]+)\*\*|\*([^*]+)\*")
    for coincidencia in patron.finditer(texto):
        partes.append(esc(texto[pos:coincidencia.start()]))
        if coincidencia.group(1) is not None:
            partes.append("<strong>" + esc(coincidencia.group(1)) + "</strong>")
        else:
            partes.append("<em>" + esc(coincidencia.group(2)) + "</em>")
        pos = coincidencia.end()
    partes.append(esc(texto[pos:]))
    return "".join(partes)


def url_licencia_directa(url):
    # Solo las rutas genéricas de estas licencias redirigen a la misma URL con barra.
    if re.fullmatch(r"https://creativecommons\.org/licenses/by(?:-sa)?/[234]\.0", url):
        return url + "/"
    return url


def enlace(texto, url, origen, errores):
    url = url_licencia_directa(url.strip())
    if texto_prohibido(url) or texto_prohibido(texto):
        errores.append(f"{origen}: no enlaces eBay, Mercado Libre ni campid. Solo la tienda propia, el curso y Amazon.")
        return esc(texto)
    if enlace_rechazado(url):
        errores.append(f"{origen}: el enlace no es válido. Usa https:// con dos barras, o una ruta del sitio.")
        return esc(texto)
    visible = marcar_enfasis(texto)
    if url.startswith(("http://", "https://")):
        host = host_de(url)
        if host != "granjarentable.com":
            return f'<a href="{esc(url)}" rel="noopener nofollow" target="_blank">{visible}</a>'
    return f'<a href="{esc(url)}">{visible}</a>'


def en_linea(texto, origen, errores):
    partes = []
    pos = 0
    patron = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)|\[([^\]]+)\]\(([^)\s]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*")
    for coincidencia in patron.finditer(texto):
        partes.append(esc(texto[pos:coincidencia.start()]))
        if coincidencia.group(1) is not None:
            alt, url = coincidencia.group(1).strip(), coincidencia.group(2)
            if not re.fullmatch(r"(?:\.\./|/)?img/blog/[a-z0-9_-]+\.webp", url):
                errores.append(f"{origen}: las imágenes inline solo pueden ser WebP locales de img/blog/.")
                partes.append(esc(coincidencia.group(0)))
            elif len(alt) < 20 or re.search(r"\bpendiente\b", alt.lower()):
                errores.append(f"{origen}: cada imagen inline necesita un texto alt descriptivo.")
                partes.append(esc(coincidencia.group(0)))
            else:
                partes.append(
                    f'<img class="post-inline-image" src="{esc(url)}" alt="{esc(alt)}" '
                    f'loading="lazy" decoding="async" width="{ANCHO_FOTO}" height="{ALTO_FOTO}">')
        elif coincidencia.group(3) is not None:
            partes.append(enlace(coincidencia.group(3), coincidencia.group(4), origen, errores))
        elif coincidencia.group(5) is not None:
            partes.append("<strong>" + esc(coincidencia.group(5)) + "</strong>")
        else:
            partes.append("<em>" + esc(coincidencia.group(6)) + "</em>")
        pos = coincidencia.end()
    partes.append(esc(texto[pos:]))
    return "".join(partes)


def es_lista_numerada(linea):
    return bool(re.match(r"\d+\.\s+\S", linea.strip()))


def texto_plano(texto):
    texto = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", str(texto))
    texto = texto.replace("**", "")
    texto = re.sub(r"(?<!\*)\*(?!\*)", "", texto)
    return re.sub(r"\s+", " ", texto).strip()


def extraer_faq(texto):
    """Preguntas bajo un apartado «Preguntas frecuentes», con el texto visible."""
    lineas = str(texto).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    faqs = []
    en_faq = False
    pregunta = None
    buf = []

    def cerrar():
        nonlocal pregunta, buf
        if pregunta:
            respuesta = texto_plano(" ".join(buf))
            if respuesta:
                faqs.append((pregunta, respuesta))
        pregunta = None
        buf = []

    for linea in lineas:
        if linea.startswith("## "):
            cerrar()
            en_faq = "preguntas frecuentes" in linea.lower()
            continue
        if not en_faq:
            continue
        if linea.strip() == FIN_FAQ:
            cerrar()
            en_faq = False
            continue
        if linea.startswith("### "):
            cerrar()
            pregunta = texto_plano(linea[4:])
            continue
        if linea.strip():
            buf.append(linea.strip())
    cerrar()
    return faqs


def es_separador(linea):
    celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
    return bool(celdas) and all(re.fullmatch(r":?-{3,}:?", c) for c in celdas)


def celdas_de(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def markdown_a_html(texto, origen, errores):
    if marca_reservada(texto):
        errores.append(f"{origen}: el texto lleva una marca reservada. Quítale las arrobas dobles.")
    # Los nombres de algunos documentos oficiales contienen «broiler» en la
    # URL; valida el texto visible del enlace, no su destino técnico.
    texto_visible_para_vocabulario = re.sub(r"\]\([^\n)]*\)", "]()", texto)
    if VOCABULARIO.search(texto_visible_para_vocabulario):
        errores.append(f"{origen}: escribe «pollos de engorde», no «pollo de carne» ni «broiler».")
    if texto_prohibido(texto):
        errores.append(f"{origen}: el texto nombra eBay, Mercado Libre o campid. Solo se enlaza la tienda propia, el curso y Amazon.")
    lineas = texto.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    # El límite de la FAQ solo afecta al JSON-LD. Conserva el salto entre párrafos.
    lineas = ["" if linea.strip() == FIN_FAQ else linea for linea in lineas]
    html = []
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        marcador_imagen = linea.strip()
        if "![" in linea and not marcador_imagen.startswith("!["):
            errores.append(f"{origen}: cada imagen dentro del texto debe ocupar una línea independiente.")
        if marcador_imagen.startswith("!["):
            imagen_inline = re.fullmatch(r"!\[([^\]\n]+)\]\(([^)\s]+)\)", marcador_imagen)
            if not imagen_inline:
                errores.append(f"{origen}: imagen inline inválida; usa texto alternativo descriptivo y una ruta local de img/blog/.")
            else:
                alt, src = imagen_inline.groups()
                ruta_blog = re.fullmatch(r"\.\./img/blog/[a-z0-9_-]+\.webp", src)
                ruta_local = re.fullmatch(r"/?img/blog/[a-z0-9_-]+\.webp", src, re.I)
                if (not (ruta_blog or ruta_local) or len(alt.strip()) < 20
                        or re.search(r"\bpendiente\b", alt.lower())):
                    errores.append(f"{origen}: imagen inline inválida; usa texto alternativo descriptivo y una ruta local de img/blog/.")
                else:
                    html.append(
                        '<figure class="post-foto post-foto-inline">'
                        f'<img class="post-inline-image" src="{esc(src)}" alt="{esc(alt.strip())}" width="{ANCHO_FOTO}" height="{ALTO_FOTO}" loading="lazy" decoding="async">'
                        '</figure>'
                    )
            i += 1
            continue
        if not linea.strip():
            i += 1
            continue
        if linea.startswith("# "):
            errores.append(f"{origen}: el título del artículo va en los datos, no como # en el texto.")
            i += 1
            continue
        if linea.startswith("### "):
            html.append("<h3>" + en_linea(linea[4:].strip(), origen, errores) + "</h3>")
            i += 1
            continue
        if linea.startswith("## "):
            html.append("<h2>" + en_linea(linea[3:].strip(), origen, errores) + "</h2>")
            i += 1
            continue
        imagen_inline = re.fullmatch(r"!\[([^\]]+)\]\(([^)\s]+)\)", linea.strip())
        if imagen_inline:
            alt, src = imagen_inline.groups()
            if not alt.strip() or not re.fullmatch(r"/?img/[a-z0-9/_-]+\.(?:webp|png|jpe?g)", src, re.I):
                errores.append(f"{origen}: imagen inline inválida; usa texto alternativo y una ruta local /img/.")
            else:
                html.append(
                    '<figure class="post-foto post-foto-inline"><img src="' + esc(src)
                    + '" alt="' + esc(alt.strip())
                    + '" width="1200" height="675" loading="lazy" decoding="async"></figure>'
                )
            i += 1
            continue
        if linea.lstrip().startswith(("- ", "* ")):
            items = []
            while i < len(lineas) and lineas[i].lstrip().startswith(("- ", "* ")):
                items.append(en_linea(lineas[i].lstrip()[2:].strip(), origen, errores))
                i += 1
            html.append("<ul class=\"steps\">\n" + "".join(f"<li>{item}</li>\n" for item in items) + "</ul>")
            continue
        if es_lista_numerada(linea):
            items = []
            while i < len(lineas):
                actual = lineas[i]
                if not actual.strip():
                    j = i + 1
                    while j < len(lineas) and not lineas[j].strip():
                        j += 1
                    if j < len(lineas) and es_lista_numerada(lineas[j]):
                        i = j
                        continue
                    break
                if not es_lista_numerada(actual):
                    break
                partes = [re.sub(r"^\d+\.\s+", "", actual.strip())]
                while i + 1 < len(lineas) and lineas[i + 1].startswith((" ", "\t")) and lineas[i + 1].strip():
                    i += 1
                    partes.append(lineas[i].strip())
                items.append(en_linea(" ".join(partes), origen, errores))
                i += 1
            html.append("<ol class=\"steps\">\n" + "".join(f"<li>{item}</li>\n" for item in items) + "</ol>")
            continue
        if "|" in linea and i + 1 < len(lineas) and es_separador(lineas[i + 1]):
            cabecera = celdas_de(linea)
            i += 2
            filas = []
            while i < len(lineas) and "|" in lineas[i] and lineas[i].strip():
                filas.append(celdas_de(lineas[i]))
                i += 1
            thead = "".join(f"<th>{en_linea(c, origen, errores)}</th>" for c in cabecera)
            cuerpo = []
            for fila in filas:
                cuerpo.append("<tr>" + "".join(f"<td>{en_linea(c, origen, errores)}</td>" for c in fila) + "</tr>")
            html.append("<div class=\"tabla\"><table>\n<thead><tr>" + thead + "</tr></thead>\n<tbody>\n"
                        + "\n".join(cuerpo) + "\n</tbody></table></div>")
            continue
        buf = [linea.strip()]
        i += 1
        while i < len(lineas) and lineas[i].strip():
            siguiente = lineas[i]
            if siguiente.startswith("#") or siguiente.lstrip().startswith(("- ", "* ")):
                break
            if "|" in siguiente and i + 1 < len(lineas) and es_separador(lineas[i + 1]):
                break
            buf.append(siguiente.strip())
            i += 1
        html.append("<p>" + en_linea(" ".join(buf), origen, errores) + "</p>")
    salida = "\n".join(html)
    return salida.replace("{{", "&#123;&#123;").replace("{%", "&#123;%")


def cargar_catalogo(raiz):
    ruta = None
    for candidato in (raiz / "data" / "catalogo.json", raiz / "_archivo-tienda" / "catalogo.json"):
        if candidato.is_file():
            ruta = candidato
            break
    if ruta is None:
        return {}
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    return {item["id"]: item for item in datos if "id" in item}


def titulo_leccion(raiz, codigo):
    ruta = raiz / "lecciones" / f"{codigo}.html"
    if not ruta.is_file():
        return None
    coincidencia = re.search(r"<h1>(.*?)</h1>", ruta.read_text(encoding="utf-8"), re.S)
    if not coincidencia:
        return None
    texto = re.sub(r"<[^>]+>", "", coincidencia.group(1))
    return re.sub(r"\s+", " ", texto).strip()


def revisar_imagen(raiz, rel, ancho, alto, origen, etiqueta):
    if not rel or ".." in rel.split("/") or not re.fullmatch(r"img/blog/[a-z0-9_-]+\.webp", rel):
        raise Fallo(f"{origen}: {etiqueta} tiene que ser un archivo img/blog/nombre.webp (sin mayúsculas ni carpetas raras).")
    ruta = raiz / rel
    if not ruta.is_file():
        raise Fallo(f"{origen}: no está el archivo {rel}.")
    medida = medida_webp(ruta)
    if medida != (ancho, alto):
        visto = f"{medida[0]}×{medida[1]}" if medida else "no es un webp válido"
        raise Fallo(f"{origen}: {etiqueta} ({rel}) mide {visto} y tiene que medir {ancho}×{alto}.")


def clasificar(datos, origen, anterior=None, exigir=False):
    """El front matter prevalece sobre la migración inicial. No se infiere nada por slug."""
    anterior = anterior or {}
    etiquetas = {}
    for campo, tabla in (("especies", ESPECIES), ("temas", TEMAS), ("nivel", NIVELES)):
        if campo not in datos and campo not in anterior:
            if exigir:
                raise Fallo(f"{origen}: falta {campo} para publicar.")
            etiquetas[campo] = "" if campo == "nivel" else []
            continue
        valor = datos.get(campo, anterior.get(campo))
        if campo == "nivel":
            if not isinstance(valor, str) or valor not in tabla:
                raise Fallo(f"{origen}: nivel debe ser uno de {', '.join(tabla)}.")
        elif not isinstance(valor, list) or not valor or any(
                not isinstance(e, str) or e not in tabla for e in valor):
            raise Fallo(f"{origen}: {campo} debe ser una lista con valores de {', '.join(tabla)}.")
        elif len(set(valor)) != len(valor):
            raise Fallo(f"{origen}: {campo} contiene valores repetidos.")
        elif campo == "temas" and len(valor) > 3:
            raise Fallo(f"{origen}: temas admite como máximo 3 valores.")
        etiquetas[campo] = valor
    return etiquetas


def clasificacion_anterior(raiz):
    ruta = raiz / "blog" / "plantillas" / "clasificacion.json"
    try:
        fichas = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Fallo(f"No se pudo leer blog/plantillas/clasificacion.json: {exc}") from exc
    if not isinstance(fichas, dict):
        raise Fallo("clasificacion.json debe contener un objeto por dirección de artículo.")
    for slug, ficha in fichas.items():
        if not isinstance(ficha, dict) or set(ficha) != {"especies", "temas", "nivel"}:
            raise Fallo(f"clasificacion.json: metadatos incompletos o desconocidos en {slug}.")
        clasificar(ficha, "clasificacion.json · " + slug, exigir=True)
    return fichas


def cargar_posts(raiz, incluir_borradores):
    carpeta = raiz / CARPETA_POSTS
    errores = []
    posts = []
    if not carpeta.is_dir():
        return posts, errores
    try:
        anteriores = clasificacion_anterior(raiz)
    except Fallo as exc:
        return [], [str(exc)]
    catalogo = cargar_catalogo(raiz)
    vistos = set()
    for ruta in sorted(carpeta.glob("*.md")):
        origen = f"{CARPETA_POSTS}/{ruta.name}"
        try:
            datos, cuerpo = parsear_frontmatter(ruta.read_text(encoding="utf-8"), origen)
        except Fallo as exc:
            errores.append(str(exc))
            continue
        except UnicodeError:
            errores.append(f"{origen}: el archivo no está en UTF-8.")
            continue
        try:
            post = normalizar(raiz, ruta, datos, cuerpo, origen, catalogo, incluir_borradores, anteriores)
        except Fallo as exc:
            errores.append(str(exc))
            continue
        if post["slug"] in vistos:
            errores.append(f"{origen}: ya hay otro post con la dirección {post['slug']}.")
            continue
        vistos.add(post["slug"])
        posts.append(post)
    return posts, errores


def campo(datos, clave):
    valor = datos.get(clave, "")
    if isinstance(valor, list):
        return valor
    return str(valor).strip()


def exigir_largo(texto, maximo, origen, nombre):
    if len(texto) > maximo:
        raise Fallo(f"{origen}: {nombre} tiene {len(texto)} caracteres. El máximo es {maximo}.")


def exigir_limpio(texto, origen, nombre):
    if not str(texto).strip():
        return
    if marca_reservada(texto):
        raise Fallo(f"{origen}: {nombre} lleva una marca reservada. Quítale las arrobas dobles.")
    if texto_prohibido(texto):
        raise Fallo(f"{origen}: {nombre} nombra eBay, Mercado Libre o campid. No se publica.")
    if VOCABULARIO.search(str(texto)):
        raise Fallo(f"{origen}: escribe «pollos de engorde», no «pollo de carne» ni «broiler».")


def normalizar(raiz, ruta, datos, cuerpo, origen, catalogo, incluir_borradores, anteriores=None):
    nombre = ruta.stem
    coincidencia = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-(.+)", nombre)
    slug = coincidencia.group(2) if coincidencia else nombre
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in RESERVADOS or slug.startswith("pagina-"):
        raise Fallo(f"{origen}: el nombre del archivo no vale como dirección ({slug}).")
    titulo = campo(datos, "titulo")
    if not titulo:
        raise Fallo(f"{origen}: falta el titulo.")
    titulo_seo = campo(datos, "titulo_seo") or titulo
    respuesta = campo(datos, "respuesta")
    if not isinstance(respuesta, str):
        raise Fallo(f"{origen}: la respuesta debe ser una frase en texto plano.")
    exigir_limpio(respuesta, origen, "la respuesta")
    descripcion = campo(datos, "descripcion")
    if not descripcion:
        raise Fallo(f"{origen}: falta la descripcion.")
    limite_titulo = TITULO_MAX_EXTRA.get(slug, MAX_TITULO)
    exigir_largo(titulo, limite_titulo, origen, "el titulo")
    exigir_largo(titulo_seo, limite_titulo, origen, "el titulo")
    exigir_largo(descripcion, MAX_DESCRIPCION, origen, "la descripcion")
    exigir_limpio(titulo, origen, "el titulo")
    exigir_limpio(titulo_seo, origen, "el titulo")
    exigir_limpio(descripcion, origen, "la descripcion")
    cat = campo(datos, "categoria")
    if cat not in CATS:
        raise Fallo(f"{origen}: categoria tiene que ser una de estas opciones: {', '.join(CATS)}.")
    if "fecha" not in datos or not str(datos.get("fecha", "")).strip():
        raise Fallo(f"{origen}: falta la fecha.")
    fecha = a_fecha(datos["fecha"], origen, "fecha")
    actualizado = fecha
    if str(datos.get("actualizado", "")).strip():
        actualizado = a_fecha(datos["actualizado"], origen, "actualizado")
    if "borrador" in datos and str(datos.get("borrador", "")).strip() != "":
        borrador = a_bool(datos["borrador"], origen, "borrador")
    else:
        borrador = True
    sin_promociones = (
        a_bool(datos["sin_promociones"], origen, "sin_promociones")
        if "sin_promociones" in datos else False
    )
    for alt, url in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", cuerpo):
        if re.fullmatch(r"\.\./img/blog/[a-z0-9_-]+\.webp", url):
            rel = url[3:]
        elif re.fullmatch(r"/?img/blog/[a-z0-9_-]+\.webp", url):
            rel = url.lstrip("/")
        else:
            raise Fallo(f"{origen}: las imágenes inline solo pueden ser WebP locales de img/blog/.")
        if len(alt.strip()) < 20 or re.search(r"\bpendiente\b", alt.lower()):
            raise Fallo(f"{origen}: cada imagen inline necesita un texto alt descriptivo.")
        revisar_imagen(raiz, rel, ANCHO_FOTO, ALTO_FOTO, origen, "imagen inline")
    guia = campo(datos, "guia") or CATS[cat]["guia"]
    if guia not in GUIAS:
        raise Fallo(f"{origen}: guia tiene que ser empezar, espacio o incubadora.")
    leccion = campo(datos, "leccion").lower()
    if leccion and not titulo_leccion(raiz, leccion):
        raise Fallo(f"{origen}: no existe la lección {leccion}.")
    producto = campo(datos, "producto")
    if producto and (producto not in catalogo or not (raiz / "producto" / f"{producto}.html").is_file()):
        raise Fallo(f"{origen}: producto tiene que ser una ficha de producto/ que esté en el catálogo.")
    video = campo(datos, "video")
    if video and not re.fullmatch(r"[A-Za-z0-9_-]{6,20}", video):
        raise Fallo(f"{origen}: video tiene que ser el id de YouTube, sin la dirección completa.")
    video_titulo = campo(datos, "video_titulo")
    if video_titulo:
        if not video or not isinstance(video_titulo, str):
            raise Fallo(f"{origen}: video_titulo requiere un video y un título de texto.")
        exigir_limpio(video_titulo, origen, "video_titulo")
    red = campo(datos, "red")
    if red:
        exigir_limpio(red, origen, "red")
        if enlace_rechazado(red) or not red.startswith("https://") or host_de(red) in ("",):
            raise Fallo(f"{origen}: red tiene que ser un enlace https (o dejarse vacío).")
    fuentes = datos.get("fuentes", "")
    if fuentes == "":
        fuentes = []
    if not isinstance(fuentes, list) or not all(isinstance(x, str) and x.strip() for x in fuentes):
        raise Fallo(f"{origen}: fuentes es una lista de textos.")
    for fuente in fuentes:
        exigir_limpio(fuente, origen, "fuentes")
    relacionados = datos.get("relacionados", "")
    if relacionados == "":
        relacionados = []
    if not isinstance(relacionados, list):
        raise Fallo(f"{origen}: relacionados es una lista de direcciones de artículos.")
    rel_limpios = []
    for item in relacionados:
        slug_rel = str(item).strip()
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug_rel):
            raise Fallo(f"{origen}: relacionados tiene una dirección que no vale ({slug_rel}).")
        if slug_rel in rel_limpios:
            raise Fallo(f"{origen}: relacionados repite {slug_rel}.")
        rel_limpios.append(slug_rel)
    if len(rel_limpios) > 3:
        raise Fallo(f"{origen}: relacionados admite como mucho 3 artículos.")
    autor = campo(datos, "autor") or AUTOR
    exigir_limpio(autor, origen, "autor")
    noindex = False
    if "noindex" in datos and str(datos.get("noindex", "")).strip() != "":
        noindex = a_bool(datos["noindex"], origen, "noindex")
    sin_promociones = False
    if "sin_promociones" in datos and str(datos.get("sin_promociones", "")).strip() != "":
        sin_promociones = a_bool(datos["sin_promociones"], origen, "sin_promociones")
    imagen = campo(datos, "imagen")
    imagen_og = campo(datos, "imagen_og")
    imagen_alt = campo(datos, "imagen_alt")
    exigir_limpio(imagen_alt, origen, "imagen_alt")
    if isinstance(datos.get("imagen_credito"), list):
        raise Fallo(f"{origen}: imagen_credito tiene que ser un texto, no una lista.")
    imagen_credito = campo(datos, "imagen_credito")
    imagen_credito_html = render_credito(imagen_credito, origen) if imagen_credito else ""
    se_publica = (not borrador) or incluir_borradores
    if imagen or se_publica:
        if not imagen:
            raise Fallo(f"{origen}: sin imagen no se publica. Sube un webp de {ANCHO_FOTO}×{ALTO_FOTO} a img/blog/.")
        revisar_imagen(raiz, imagen, ANCHO_FOTO, ALTO_FOTO, origen, "imagen")
        if not imagen_og:
            raise Fallo(f"{origen}: falta imagen_og, el webp de {ANCHO_OG}×{ALTO_OG} para redes.")
        revisar_imagen(raiz, imagen_og, ANCHO_OG, ALTO_OG, origen, "imagen_og")
        if len(imagen_alt) < 20 or re.search(r"\bpendiente\b", imagen_alt.lower()):
            raise Fallo(f"{origen}: imagen_alt tiene que describir la foto (más de unas palabras, nunca «pendiente»).")
    for alt, url in re.findall(r"!\[([^\]\n]+)\]\(([^)\s]+)\)", cuerpo):
        if re.fullmatch(r"\.\./img/blog/[a-z0-9_-]+\.webp", url):
            rel = url[3:]
        elif re.fullmatch(r"/?img/blog/[a-z0-9_-]+\.webp", url):
            rel = url.lstrip("/")
        else:
            raise Fallo(f"{origen}: las imágenes dentro del texto deben ser WebP locales de img/blog/.")
        if len(alt.strip()) < 20 or re.search(r"\bpendiente\b", alt.lower()):
            raise Fallo(f"{origen}: cada imagen dentro del texto necesita un texto alt descriptivo de al menos 20 caracteres.")
        revisar_imagen(raiz, rel, ANCHO_FOTO, ALTO_FOTO, origen, "imagen dentro del texto")
    errores_md = []
    html = markdown_a_html(cuerpo, origen, errores_md)
    if errores_md:
        raise Fallo(" ".join(errores_md))
    imagen_800 = ""
    if imagen.endswith(".webp"):
        candidata = imagen[:-5] + "-800.webp"
        if (raiz / candidata).is_file():
            imagen_800 = candidata
    # El formato antiguo no tenía estos tres campos. No inferirlos del título.
    # Si hay ficha o algún campo, validar el conjunto completo antes de publicar.
    ficha = (anteriores or {}).get(slug)
    tiene_campos = ficha is not None or any(k in datos for k in ("especies", "temas", "nivel"))
    etiquetas = clasificar(datos, origen, ficha, exigir=not borrador and tiene_campos)
    return {
        **etiquetas,
        "origen": origen,
        "slug": slug,
        "titulo": titulo,
        "titulo_seo": titulo_seo,
        "descripcion": descripcion,
        "respuesta": respuesta,
        "categoria": cat,
        "fecha": fecha,
        "actualizado": actualizado,
        "borrador": borrador,
        "guia": guia,
        "leccion": leccion,
        "producto": producto,
        "imagen": imagen,
        "imagen_800": imagen_800,
        "imagen_og": imagen_og,
        "imagen_alt": imagen_alt,
        "imagen_credito_html": imagen_credito_html,
        "autor": autor,
        "noindex": noindex,
        "sin_promociones": sin_promociones,
        "faq": extraer_faq(cuerpo),
        "video": video,
        "video_titulo": video_titulo,
        "red": red,
        "fuentes": [x.strip() for x in fuentes],
        "relacionados": rel_limpios,
        "html": html,
        "publicar": not borrador,
    }


def fecha_larga(dia):
    return f"{dia.day} de {MESES[dia.month - 1]} de {dia.year}"


def json_seguro(obj):
    texto = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return texto.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def titulo_visible(base):
    """El <title> no pasa de 60. El sufijo solo entra si cabe entero."""
    base = str(base).rstrip()
    if len(base) + len(SUFIJO_TITULO) <= MAX_TITULO:
        return base + SUFIJO_TITULO
    return base


def poner_actual(menu, clave):
    menu = menu.replace(' aria-current="page"', "")
    if not clave:
        return menu

    def marcar(texto, nav):
        token = f'data-nav="{nav}"'
        marcado = f'{token} aria-current="page"'
        if marcado in texto or token not in texto:
            return texto
        return texto.replace(token, marcado, 1)

    menu = marcar(menu, clave)
    for grupo, claves in GRUPOS_NAV.items():
        if clave in claves:
            menu = marcar(menu, grupo)
    return menu


def menu_listo(plantilla, raiz, clave):
    return poner_actual(plantilla.replace("@@RAIZ@@", raiz), clave)


def asegurar_portada(html, hay_posts):
    coincidencia = re.search(r'(<div class="shop-links">)(.*?)(</div>)', html, re.S)
    if not coincidencia:
        return html
    bloque = coincidencia.group(2)
    if not hay_posts:
        bloque = re.sub(r'\n?<a class="btn sec" href="blog/">Artículos</a>', "", bloque, count=1)
        return html[:coincidencia.start(2)] + bloque + html[coincidencia.end(2):]
    if 'href="blog/"' in bloque:
        return html
    extra = '\n<a class="btn sec" href="blog/">Artículos</a>'
    if 'href="curso.html">Curso gratis</a>' in bloque:
        bloque = bloque.replace('href="curso.html">Curso gratis</a>', 'href="curso.html">Curso gratis</a>' + extra, 1)
    else:
        bloque = extra + bloque
    return html[:coincidencia.start(2)] + bloque + html[coincidencia.end(2):]


def menu_segun_posts(menu, hay_posts):
    if hay_posts:
        return menu
    return re.sub(r'\n?<a data-nav="articulos"[\s\S]*?</a>', "", menu, count=1)


def pie_segun_posts(pie, hay_posts):
    if hay_posts:
        return pie
    return re.sub(r'\n?<li><a href="(?:@@RAIZ@@|/)blog/">Artículos</a></li>', "", pie, count=1)


def pagina_sin_whatsapp(rel):
    return rel.replace("\\", "/") in SIN_WHATSAPP


def quitar_whatsapp_nav(menu):
    return re.sub(r'\n?<a class="nav-wa"[\s\S]*?</a>', "", menu, count=1)


def conservar_messenger(menu, original):
    encontrado = re.search(
        r'<a\b[^>]*(?:data-social="messenger"|m\.me/)[^>]*>[\s\S]*?</a>',
        original)
    if not encontrado:
        return menu
    enlace = encontrado.group(0)
    if "m.me/" in menu or 'data-social="messenger"' in menu:
        return menu
    if "<!-- menu:fin -->" in menu:
        return menu.replace("<!-- menu:fin -->", enlace + "\n<!-- menu:fin -->", 1)
    return menu + "\n" + enlace


def limpiar_whatsapp(html):
    html = quitar_whatsapp_nav(html)
    html = re.sub(r'\n?<a class="wa-float"[\s\S]*?</a>', "", html, count=1)
    html = re.sub(
        r'\n?<li>\s*<a[^>]*data-social="whatsapp"[^>]*>[\s\S]*?</a>\s*</li>',
        "", html, count=1)
    return html


def poner_version(html):
    # Actualiza los enlaces directos que no forman parte del pie compartido.
    html = html.replace(
        'href="https://www.facebook.com/GranjaRentable"',
        'href="https://www.facebook.com/profile.php?id=61593911055211"',
    )
    # Los pies antiguos aún tienen el marcador; el enlace debe funcionar sin JavaScript.
    html = html.replace(
        'data-social="tiktok" href="#tiktok-pendiente"',
        'data-social="tiktok" href="https://www.tiktok.com/@granjarentable"',
    ).replace(">TikTok (pendiente)<", ">TikTok<")
    for nombre in (
            "css/estilo.css", "css/blog.css", "js/boot.js", "js/blog.js",
            "js/site.js", "js/app.js", "js/config.js", "js/hero.js", "css/inicio.css",
            "js/ofertas.js", "js/registro-banners.js",
            "js/blog-buscar.js", "css/blog-buscar.css", "js/fichas-buscar.js", "css/fichas-buscar.css", "js/calculadoras.js", "js/lista.js", "js/guias.js", "js/auth.js"):
        version = VERSION_BANNERS if nombre in {"js/ofertas.js", "js/registro-banners.js"} else VERSION_ACTIVOS
        if nombre == "css/blog.css":
            version = VERSION_BLOG_CSS
        if nombre == "css/estilo.css":
            version = VERSION_ESTILO
        if nombre == "js/fichas-buscar.js":
            version = "20261128-comparar-razas"
        if nombre == "css/fichas-buscar.css":
            version = "20261203-comparar-razas"
        if 'data-publicidad-discreta' in html and nombre in {"js/app.js", "js/config.js"}:
            version = VERSION_PUBLICIDAD
        if nombre == "js/hero.js":
            version = VERSION_PORTADA
        if nombre == "css/inicio.css":
            version = VERSION_CSS_PORTADA
        html = re.sub(
            rf'((?:href|src)="[^"]*?{re.escape(nombre)})(?:\?v=[\w.-]+)?"',
            rf'\1?v={version}"',
            html)
    return html


def quitar_comprar(html):
    """El botón Comprar de la cabecera iba a la tienda física, que ya no se publica."""
    return re.sub(r'\n?<a class="btn gold js-comprar"[^>]*>\s*Comprar\s*</a>', "", html)


def aplicar_menu(html, rel, menu_html, pie_html, hay_posts):
    html = quitar_comprar(html)
    # Los pies estáticos anteriores al blog omitían el segundo apellido.
    # Solo se normalizan sus dos firmas, sin cambiar créditos del contenido.
    def firma_pie(m):
        return re.sub(r"<p>Juan Pablo González(, creador educativo de avicultura)?</p>",
                      lambda p: f"<p>{esc(AUTOR)}{p[1] or ''}</p>", m[0])

    html = re.sub(r'<footer class="foot">.*?</footer>', firma_pie, html, flags=re.S)
    if 'id="site-nav"' not in html:
        return poner_version(html), False
    raiz = raiz_de(rel)
    clave = clave_nav(rel)
    if clave in ("razas", "pollos", "enfermedades", "guias"):
        # Estas fichas e índices conservan el logo y las migas fuera del menú común.
        inicio = raiz + "index.html"
        html = html.replace(f'<a class="brand" href="{inicio}">', '<a class="brand" href="/">', 1)
        html = html.replace(f'<a href="{inicio}">Inicio</a>', '<a href="/">Inicio</a>', 1)
    menu = menu_listo(menu_html, raiz, clave)
    if pagina_sin_whatsapp(rel):
        menu = conservar_messenger(quitar_whatsapp_nav(menu), html)
    elif rel.replace("\\", "/") == "premium.html":
        menu = conservar_messenger(menu, html)
    pie = pie_html.replace("@@RAIZ@@", raiz).rstrip("\n")
    menu = menu.rstrip("\n")
    if "<!-- menu:inicio -->" in html and "<!-- menu:fin -->" in html:
        html = re.sub(r"<!-- menu:inicio -->.*?<!-- menu:fin -->", lambda _: menu, html, count=1, flags=re.S)
    else:
        html, n = re.subn(
            r'(<nav id="site-nav" class="nav" aria-label="Principal">).*?(</nav>)',
            lambda m: m.group(1) + "\n" + menu + m.group(2),
            html, count=1, flags=re.S)
        if n != 1:
            raise Fallo(f"{rel}: tiene el menú, pero no pude sustituirlo.")
    if "<!-- pie-sitio:inicio -->" in html and "<!-- pie-sitio:fin -->" in html:
        html = re.sub(r"<!-- pie-sitio:inicio -->.*?<!-- pie-sitio:fin -->", lambda _: pie, html, count=1, flags=re.S)
    else:
        html, n = re.subn(
            r'(<p class="foot-brand">Sitio</p>\s*)<ul>.*?</ul>',
            lambda m: m.group(1) + pie,
            html, count=1, flags=re.S)
        if n != 1:
            raise Fallo(f"{rel}: tiene menú y no encontré la lista Sitio del pie.")
    html = re.sub(r"(<!-- menu:fin -->)\n{2,}", r"\1\n", html)
    html = re.sub(r"(<!-- pie-sitio:fin -->)\n{2,}", r"\1\n", html)
    if rel == "index.html":
        html = asegurar_portada(html, hay_posts)
    if pagina_sin_whatsapp(rel):
        html = limpiar_whatsapp(html)
    return poner_version(html), True


def anuncios_activos(raiz):
    """True solo si el interruptor de js/config.js está en true.

    Con false, o si falta el archivo, el blog no pinta huecos de anuncio.
    El piloto Adsterra inserta una sola etiqueta en el documento desde app.js tras el consentimiento;
    no debe activar los huecos heredados de cabecera y lateral.
    """
    ruta = Path(raiz) / "js" / "config.js"
    try:
        texto = ruta.read_text(encoding="utf-8")
    except OSError:
        return False
    coincidencia = re.search(r"window\.ads\s*=\s*\{([^}]*)\}", texto)
    if not coincidencia:
        return False
    if re.search(r"\badsterraPilot\s*:\s*true\b", coincidencia.group(1)):
        return False
    return re.search(r"\bactivo\s*:\s*true\b", coincidencia.group(1)) is not None


def anuncio(tamano, activo):
    if not activo:
        return ""
    return (f'<aside class="ad-inline" data-ad-size="{tamano}"><p class="ad-label">Publicidad</p>'
            f'<div class="ad-slot" data-ad-slot="{tamano}" data-ad-size="{tamano}"></div></aside>')


# ASINs que el sitio ya enlazaba. No se añaden productos nuevos.
AMAZON_POR_TEMA = {
    "incubacion": ("Incubadora Nurture Right 360", "B0793HHZ1L"),
    "bebedero": ("Copas de bebedero Lil’Clucker", "B089XZVZMP"),
    "comedero": ("Comedero de pedal Grandpa’s Feeders Standard", "B00TXW0UQK"),
}
EBOOK_POR_CLAVE = {
    "pack": ("Ebooks de Granja Rentable", "ebooks/"),
    "alimenta": ("Alimenta bien a tus ponedoras", "ebooks/#alimenta-ponedoras"),
    "elegir": ("Cómo elegir el pienso", "ebooks/#pienso-elegir"),
    "hacer": ("Cómo hacer tu propio pienso", "ebooks/#pienso-hacer"),
    "empezar": ("Guía para empezar tu granja", "ebooks/#guia-empezar"),
}


def etiqueta_amazon(raiz):
    """Vacío si js/config.js no trae amazonTag. Así el hueco de Amazon queda apagado."""
    ruta = Path(raiz) / "js" / "config.js"
    try:
        texto = ruta.read_text(encoding="utf-8")
    except OSError:
        return ""
    coincidencia = re.search(r"window\.ads\s*=\s*\{([^}]*)\}", texto)
    if not coincidencia:
        return ""
    tag = re.search(r"""amazonTag\s*:\s*["']([^"']*)["']""", coincidencia.group(1))
    return tag.group(1).strip() if tag else ""


RAZAS_TEMA_REVISADO = {
    # Revisión de Calidad (15 dic 2026), contrastada con el texto de cada ficha:
    # Andaluza azul («hoy se considera sobre todo una raza ornamental o de exposición»)
    # y Cochinchina («sobre todo se cría por su carácter y como clueca») → ornamentales;
    # Australorp («sobre todo huevo»), Euskal Oiloa, Penedesenca («acento en el huevo»)
    # y Pedresa («uso principal en huevos») → ponedoras.
    "andaluza-azul": "resto",
    "cochinchina": "resto",
    "australorp": "puesta",
    "euskal-oiloa": "puesta",
    "penedesenca": "puesta",
    "pedresa": "puesta",
}

RAZAS_CTA_POR_TEMA = {
    "puesta": {
        "arriba": "Para la puesta, la guía es",
        "abajo": "Para la puesta, sigue con",
        "abajo_la": False,
        "ancla": "alimenta-ponedoras",
        "nombre": "Alimenta bien a tus ponedoras",
    },
    "carne": {
        "arriba": "Para carne o doble propósito, la guía es",
        "abajo": "Para carne o doble propósito, sigue con",
        "abajo_la": False,
        "ancla": "pienso-hacer",
        "nombre": "Cómo hacer tu propio pienso",
    },
    "resto": {
        "arriba": "Para esta raza, la guía es",
        "abajo": "Para esta raza, sigue con la",
        "abajo_la": True,
        "ancla": "guia-empezar",
        "nombre": "Guía para empezar tu granja",
    },
}


def tema_ficha_raza(rel, html):
    """Tema de una ficha de raza: revisión de Calidad o frase de sus CTA editoriales."""
    slug = rel.rsplit("/", 1)[-1][:-5] if rel.endswith(".html") else ""
    if slug in RAZAS_TEMA_REVISADO:
        return RAZAS_TEMA_REVISADO[slug]
    ctas = " ".join(re.findall(r'<p class="gr-cta-guia">.*?</p>', html, re.S))
    if not ctas:
        return None
    if "Para la puesta, la guía es" in ctas or "Para cuidar la puesta, la guía es" in ctas:
        return "puesta"
    if "Para carne o doble propósito, la guía es" in ctas:
        return "carne"
    return "resto"


def ajustar_cta_raza(rel, html):
    """Deja los dos CTA de texto y el banner de foto de la ficha con el ebook de su tema.

    Así el texto coincide con el banner compacto, también si construir.py vuelve a
    escribir la ficha con el reparto anterior.
    """
    if not (rel.startswith("razas/") and rel.endswith(".html")):
        return html
    if rel.startswith("razas/mejores-razas-"):
        return html  # comparativas por objetivo: su CTA propio no se toca
    if 'class="gr-cta-guia"' not in html:
        return html
    tema = tema_ficha_raza(rel, html)
    if tema not in RAZAS_CTA_POR_TEMA:
        return html
    datos = RAZAS_CTA_POR_TEMA[tema]

    def cta(m):
        bloque = m.group(0)
        arriba = "utm_content=arriba" in bloque
        if arriba:
            nuevo = (f'<p class="gr-cta-guia">{datos["arriba"]} <a href="../ebooks/?utm_source=web&amp;utm_medium=ficha'
                     f'&amp;utm_campaign=razas&amp;utm_content=arriba#{datos["ancla"]}">{datos["nombre"]}</a>'
                     ', a 3,00 USD en la página de ebooks.</p>')
        else:
            nuevo = (f'<p class="gr-cta-guia">{datos["abajo"]} <a href="../ebooks/?utm_source=web&amp;utm_medium=ficha'
                     f'&amp;utm_campaign=razas&amp;utm_content=abajo#{datos["ancla"]}">{datos["nombre"]}</a>.</p>')
        if "utm_content=" not in bloque:
            return bloque
        return nuevo

    html = re.sub(r'<p class="gr-cta-guia">.*?</p>', cta, html, flags=re.S)
    html = re.sub(
        r'(<p class="gr-banner-foto"><a href="../ebooks/\?utm_source=web&amp;utm_medium=ficha&amp;utm_campaign=razas'
        r'&amp;utm_content=arriba#)[a-z-]+("><img src="../img/banners/razas/banner-ebooks)',
        lambda m: m.group(1) + datos["ancla"] + m.group(2),
        html,
    )
    return html


RAZAS_BANNER_POR_TEMA = {
    # ponedoras → «Alimenta bien a tus ponedoras»; carne o doble propósito →
    # «Cómo hacer tu propio pienso»; ornamentales y resto → «Guía para empezar tu granja».
    "puesta": "alimenta",
    "carne": "hacer",
    "resto": "empezar",
}


def ebook_y_amazon(rel, post=None, html=""):
    if rel in ("index.html", "blog/index.html") or rel.startswith("blog/pagina-"):
        return "pack", None
    if rel in ("blog/gallinas-ponedoras.html", "blog/pollos-de-engorde.html",
               "blog/incubacion.html", "blog/salud.html", "blog/alimentacion.html",
               "blog/negocios-con-gallinas.html", "blog/cuidados-codornices.html"):
        return "pack", None
    if rel in ("curso.html", "guias.html", "faq.html", "app.html", "razas.html"):
        return "empezar", None
    if rel.startswith("razas/"):
        tema = tema_ficha_raza(rel, html)
        return RAZAS_BANNER_POR_TEMA.get(tema, "empezar"), None
    if rel.startswith("calculadora"):
        return "empezar", None
    if rel.startswith("guia-incubadora") or rel == "lecciones/l03.html":
        return "empezar", "incubacion"
    if rel in ("lecciones/l04a.html", "lecciones/l04b.html"):
        return "hacer", "comedero"
    if rel.startswith("lecciones/") or rel.startswith("guia-"):
        return "empezar", None
    if rel.startswith("tienda"):
        return "hacer", "comedero"
    blob = rel.lower()
    if post:
        blob += " " + post.get("slug", "") + " " + post.get("categoria", "")
    if "codorn" in blob or "problemas-gallinero" in blob:
        return "pack", None
    if "incub" in blob:
        return "empezar", "incubacion"
    if "bebedero" in blob or "agua-" in blob:
        return "alimenta", "bebedero"
    if "comedero" in blob or "engorde" in blob:
        return "hacer", "comedero"
    if "aliment" in blob or "pienso" in blob or "ponedor" in blob:
        return "alimenta", None
    return "empezar", None


def precio_catalogo(raiz, href):
    """Precio visible del ebook en ebooks/index.html. El pack no tiene uno solo."""
    ancla = href.split("#", 1)[1] if "#" in href else ""
    if not ancla:
        return ""
    ruta = Path(raiz) / "ebooks" / "index.html"
    try:
        texto = ruta.read_text(encoding="utf-8")
    except OSError:
        return ""
    coincidencia = re.search(
        rf'id="{re.escape(ancla)}"[\s\S]{{0,2500}}?<p class="precio">([^<]+)</p>',
        texto)
    return coincidencia.group(1).strip() if coincidencia else ""


def id_banner(prefijo, clave):
    return prefijo + "-" + clave


def con_utm_interno(url, banner_id):
    """Solo enlaces de /ebooks/. Si ya hay utm, se deja. Amazon no pasa por aquí."""
    base, sep, ancla = url.partition("#")
    if "utm_" in base:
        return url
    union = "&" if "?" in base else "?"
    extra = ("utm_source=granjarentable&utm_medium=banner&utm_campaign=" + banner_id)
    salida = base + union + extra
    if sep:
        salida += "#" + ancla
    return salida


# Banner opción 1 (elegida por Pablo): logo arriba, titular corto, foto real
# de Envato Elements a la izquierda (img/banners/), precio grande y botón
# «Compra ya» que lleva a la ficha de compra del ebook.
EBOOK_ILUSTRACION = {
    "pack": "banner-pack",
    "alimenta": "banner-alimenta",
    "elegir": "banner-elegir",
    "hacer": "banner-hacer",
    "empezar": "banner-empezar",
}
EBOOK_ALT = {
    "pack": "Cesta de huevos y gallinas en la nieve",
    "alimenta": "Gallina en el nido con huevos",
    "elegir": "Gallina en el comedero",
    "hacer": "Granjero echando avena en el comedero",
    "empezar": "Gallinero rojo con gallinas",
}
EBOOK_TITULAR = {
    "pack": "Guías prácticas para tu granja",
    "alimenta": "Más huevos, mejor alimentación",
    "elegir": "Elige el pienso adecuado",
    "hacer": "Fabrica tu propio pienso",
    "empezar": "Empieza tu granja con buen pie",
}


def precio_banner(clave):
    """No hay un pack a la venta. Cada guía de este banner cuesta 3 USD."""
    if clave == "pack":
        return "3 USD cada una"
    return "3 USD"


def srcset_banner(raiz_url, clave):
    nombre = EBOOK_ILUSTRACION[clave]
    base = f"{raiz_url}img/banners/{nombre}"
    return f"{base}-360.webp 360w, {base}-720.webp 720w, {base}-1200.webp 1200w"


def alto_banner(clave):
    """Altura del WebP de 600 px que sirve de base al srcset."""
    return 397 if clave == "elegir" else 400


def html_ilustracion(raiz_url, clave, *, compacto, prioritaria, alto):
    nombre = EBOOK_ILUSTRACION[clave]
    base = f"{raiz_url}img/banners/{nombre}"
    sizes = "96px" if compacto else "(max-width: 600px) 100vw, 320px"
    carga = 'loading="eager"' if compacto else 'loading="lazy"'
    if prioritaria:
        carga = 'fetchpriority="high"'
    if alto is None:
        alto = alto_banner(clave)
    return (
        f'<img class="banner-ebook-ilustracion" src="{esc(base + ".webp")}" '
        f'srcset="{esc(srcset_banner(raiz_url, clave))}" sizes="{sizes}" '
        f'alt="{esc(EBOOK_ALT[clave])}" width="600" height="{alto}" '
        f'{carga} decoding="async">'
    )


CLASE_PUESTO = {
    "franja": "banner-ebook banner-franja",
    "completo": "banner-ebook",
    "infeed": "banner-ebook banner-infeed",
    "cierre": "banner-ebook banner-cierre",
    "compacto": "banner-ebook banner-compacto",
}


def html_banner_estatico(raiz_url, ebook_clave, amazon_tema, tag, precio="", puesto="completo",
                         *, prioritaria=False, alto=None):
    titulo, href = EBOOK_POR_CLAVE[ebook_clave]
    id_ebook = id_banner("ebook", ebook_clave)
    enlace = con_utm_interno(raiz_url + href, id_ebook)
    guia = (
        f"{titulo} · guías en PDF a 3 USD cada una"
        if ebook_clave == "pack"
        else f"Ebook en PDF: {titulo}"
    )
    clases = CLASE_PUESTO.get(puesto, "banner-ebook")
    bloque = (
        f'<aside class="{clases}" data-banner-ebook data-banner="{esc(id_ebook)}" data-banner-puesto="{esc(puesto)}">'
        f'<a class="banner-ebook-ficha" href="{esc(enlace)}">'
        f'<div class="banner-ebook-marca">'
        f'<img src="{esc(raiz_url)}img/logo-oscuro.svg" alt="" width="36" height="36" loading="lazy" decoding="async">'
        f'<span>Granja Rentable</span></div>'
        f'{html_ilustracion(raiz_url, ebook_clave, compacto=puesto == "compacto", prioritaria=prioritaria, alto=alto)}'
        f'<div class="banner-ebook-texto">'
        f'<p class="banner-ebook-titulo">{esc(EBOOK_TITULAR[ebook_clave])}</p>'
        f'<p class="banner-ebook-guia">{esc(guia)}</p>'
        f'<p class="banner-ebook-precio">{esc(precio_banner(ebook_clave))}</p>'
        f'<span class="banner-ebook-cta">Compra ya</span>'
        f'</div></a></aside>'
    )
    if tag and amazon_tema in AMAZON_POR_TEMA and puesto == "completo":
        bloque += html_banner_amazon(amazon_tema, tag, "cierre")
    return bloque


def html_banner_amazon(amazon_tema, tag, puesto="cierre"):
    if not tag or amazon_tema not in AMAZON_POR_TEMA:
        return ""
    nombre, asin = AMAZON_POR_TEMA[amazon_tema]
    url = f"https://www.amazon.com/dp/{asin}?tag={tag}"
    return (f'<aside class="banner-amazon banner-{puesto}" data-banner-amazon data-banner="{esc(id_banner("amazon", amazon_tema))}" data-banner-puesto="{esc(puesto)}">'
            f'<p><small>Enlace de afiliado</small></p>'
            f'<p><a rel="sponsored nofollow noopener" target="_blank" href="{esc(url)}">{esc(nombre)}</a></p>'
            f'</aside>')


def html_banner_tienda(raiz_url, banner_id, puesto):
    destino = esc(raiz_url + "tienda/")
    imagen = esc(raiz_url + "img/hero-tienda-amazon.webp")
    return (
        f'<aside class="gr-amazon-banner" data-banner="{esc(banner_id)}" data-banner-puesto="{esc(puesto)}" aria-label="Tienda de Granja Rentable en Amazon.com">'
        f'<div class="gr-amazon-banner-imagen"><img src="{imagen}" alt="Gallinas junto a un comedero y un bebedero en un gallinero" width="500" height="333" loading="lazy" decoding="async"></div>'
        '<div class="gr-amazon-banner-contenido">'
        '<p class="gr-amazon-banner-kicker">SELECCIÓN GRANJA RENTABLE · AMAZON.COM</p>'
        '<h2>Material práctico para tu granja</h2>'
        '<p>Comederos, bebederos, incubadoras y soluciones para el gallinero en un solo catálogo.</p>'
        f'<p class="gr-amazon-banner-acciones"><a class="gr-amazon-banner-cta" href="{destino}">Explorar la tienda Amazon <span aria-hidden="true">→</span></a></p>'
        '<p class="gr-amazon-banner-aviso">Enlaces de afiliado: podemos recibir una comisión. Amazon.com confirma precio, disponibilidad y envío.</p>'
        '</div></aside>'
    )


def html_banner(raiz_url, ebook_clave, amazon_tema, tag, precio=""):
    """Ofertas propias y de afiliación; el contenido inicial funciona sin JS."""
    ofertas = []
    claves = list(dict.fromkeys([ebook_clave, "alimenta", "elegir", "hacer", "empezar"]))
    for clave in claves:
        titulo, href = EBOOK_POR_CLAVE[clave]
        ofertas.append({"id": id_banner("ebook", clave), "tipo": "ebook",
                        "titulo": EBOOK_TITULAR[clave], "descripcion": titulo,
                        "href": raiz_url + href, "precio": precio_banner(clave),
                        "imagen": raiz_url + "img/banners/" + EBOOK_ILUSTRACION[clave] + ".webp",
                        "width": 600, "height": alto_banner(clave),
                        "srcset": srcset_banner(raiz_url, clave),
                        "sizes": "(max-width: 600px) 40vw, 280px",
                        "alt": EBOOK_ALT[clave]})
    imagenes = {
        "comedero": "comedero-de-pedal-grandpa-s-feeders-20-lb-antirratas.webp",
        "bebedero": "copas-bebedero-automaticas-lil-clucker-para-gallinas-5-uds.webp",
    }
    if tag:
        for tema in dict.fromkeys([amazon_tema, "comedero", "bebedero"]):
            if tema not in imagenes:
                continue
            nombre, asin = AMAZON_POR_TEMA[tema]
            ofertas.append({"id": id_banner("amazon", tema), "tipo": "amazon",
                            "titulo": nombre, "descripcion": "Consulta la versión, el precio y el envío en Amazon.com.",
                            "href": f"https://www.amazon.com/dp/{asin}?tag={tag}",
                            "precio": "Ver precio en Amazon.com",
                            "imagen": raiz_url + "img/productos/" + imagenes[tema], "alt": nombre})
    datos = esc(json.dumps(ofertas, ensure_ascii=False))
    inicial = html_banner_estatico(raiz_url, ebook_clave, amazon_tema, tag, precio)
    return (f'<section class="promo-carousel" data-promo-carousel data-ofertas="{datos}" '
            'aria-label="Ebooks y material para tu granja">'
            '<div data-promo-items>' + inicial + '</div>'
            '<div class="promo-controls" data-promo-controls hidden>'
            '<button type="button" data-promo-prev aria-label="Oferta anterior">Anterior</button>'
            '<span data-promo-status aria-live="off"></span>'
            '<button type="button" data-promo-pause>Pausar</button>'
            '<button type="button" data-promo-next aria-label="Oferta siguiente">Siguiente</button>'
            '</div></section>')


PAGINAS_BANNER = {
    "index.html", "razas.html",
    "curso.html", "calculadoras.html", "calculadora.html", "faq.html",
    "app.html", "guias.html",
    "lecciones/l01.html", "lecciones/l02.html", "lecciones/l03.html",
    "lecciones/l04a.html", "lecciones/l04b.html",
}


def pagina_con_banner(rel):
    if rel in PAGINAS_BANNER:
        return True
    if rel.startswith(("guia-", "razas/")) and rel.endswith(".html"):
        return True
    return rel.startswith("blog/") and rel.endswith(".html")


def es_listado(rel):
    if rel in ("blog/index.html", "razas.html", "guias.html"):
        return True
    if rel.startswith("blog/pagina-"):
        return True
    if not (rel.startswith("blog/") and rel.endswith(".html")):
        return False
    return rel.rsplit("/", 1)[-1][:-5] in SLUGS_CAT


def otras_claves(clave):
    return [c for c in ("pack", "alimenta", "elegir", "hacer", "empezar") if c != clave]


def quitar_banners(html):
    # Simétrico con insertar_en/_volcar_cortes: cada bloque se inserta con
    # exactamente un salto delante (y los que comparten punto se unen con
    # uno), así que al retirarlo se consume ese único salto si está. Sin
    # esto cada pasada dejaba una línea en blanco más en la unión; los
    # blancos editoriales del resto del documento no se tocan.
    html = re.sub(r'\n?[ \t]*<section class="promo-carousel"[\s\S]*?</section>', '', html)
    anterior = None
    while anterior != html:
        anterior = html
        html = re.sub(
            r'\n?[ \t]*<aside class="[^"]*\bbanner-(?:ebook|amazon)\b[^"]*"[\s\S]*?</aside>',
            '', html, count=1)
    html = re.sub(r'\n?[ \t]*<div class="anuncios-arriba"[^>]*>\s*</div>', '', html)
    html = re.sub(r'\n?[ \t]*<div class="anuncio-tercio"[^>]*>\s*</div>', '', html)
    return html


def quitar_promociones_articulo(html):
    """Quita banners, accesos a ebooks y enlaces comerciales de páginas marcadas."""
    html = quitar_banners(html)
    html = re.sub(
        r'<div class="nav-drop">\s*<div class="nav-row">[\s\S]*?data-nav="tienda"[\s\S]*?</div>'
        r'\s*<div class="nav-sub" id="nav-tienda">[\s\S]*?</div>\s*</div>',
        '', html, flags=re.I)
    html = re.sub(
        r'<a\b(?=[^>]*\bhref=["\'][^"\']*(?:afiliados|registro|tienda|ebooks|amazon|premium|condiciones-venta))[^>]*>[\s\S]*?</a>',
        '', html, flags=re.I)
    html = re.sub(
        r'<section\b(?=[^>]*aria-labelledby=["\']premium-titulo["\'])[^>]*>[\s\S]*?</section>',
        '', html, flags=re.I)
    html = re.sub(r'<div\b[^>]*>\s*<p class="foot-brand">Ebooks y tienda</p>[\s\S]*?</div>', '', html, flags=re.I)
    html = re.sub(
        r'<div\b[^>]*>\s*<p class="foot-brand">Guías en PDF</p>\s*<ul>(?:\s*<li>\s*</li>\s*)*</ul>\s*</div>',
        '', html, flags=re.I)
    html = re.sub(r'<a\b(?=[^>]*\bclass=["\'][^"\']*\bnav-ebooks\b)[^>]*>[\s\S]*?</a>', '', html, flags=re.I)
    html = re.sub(r'<a\b(?=[^>]*\bhref=["\'][^"\']*ebooks/)[^>]*>[\s\S]*?</a>', '', html, flags=re.I)
    html = re.sub(r'<a\b(?=[^>]*\bhref=["\'][^"\']*condiciones-venta\.html)[^>]*>[\s\S]*?</a>', '', html, flags=re.I)
    html = re.sub(r'<p>(?:(?!</p>)[\s\S])*ventas@granjarentable\.com(?:(?!</p>)[\s\S])*</p>', '', html, flags=re.I)
    html = re.sub(r'<li>\s*</li>', '', html, flags=re.I)
    return html

def parrafos_utiles(html, desde, hasta):
    utiles = []
    for coincidencia in re.finditer(r'<p(?:\s[^>]*)?>[\s\S]*?</p>', html[desde:hasta]):
        frag = coincidencia.group(0)
        if any(marca in frag for marca in (
                'ad-label', 'class="crumb"', 'class="crumbs"', 'class="post-meta"',
                'post-volver', 'class="fuentes"', 'banner-ebook')):
            continue
        absoluto = desde + coincidencia.start()
        previo = html[desde:absoluto]
        if previo.count('<aside') > previo.count('</aside>'):
            continue
        utiles.append(coincidencia)
    return utiles


def punto_franja(html):
    """Después del título y del párrafo de intro. Nunca antes del h1."""
    hero = re.search(r'<section class="gr-hero\b[\s\S]*?</section>', html)
    if hero and hero.start() < html.find('</main>'):
        # Las 5 hojas van pegadas al hero: el banner entra después, no entre medias.
        hojas = re.match(r'\s*<section class="gr-section" id="hojas"[\s\S]*?</section>', html[hero.end():])
        if hojas:
            return hero.end() + hojas.end()
        accesos = re.match(r'\s*<nav class="gr-shortcuts"[^>]*>[\s\S]*?</nav>', html[hero.end():])
        return hero.end() + accesos.end() if accesos else hero.end()
    cabecera = re.search(r'<header class="[^"]*\bpost-head\b[^"]*">[\s\S]*?</header>', html)
    if cabecera:
        return cabecera.end()
    h1 = re.search(r'</h1>', html)
    if not h1:
        main = re.search(r'<main\b[^>]*>', html)
        return main.end() if main else None
    pos = h1.end()
    intro = re.match(r'(\s*<p(?:\s[^>]*)?>[\s\S]*?</p>)', html[pos:])
    if intro and 'banner-ebook' not in intro.group(1):
        pos += intro.end()
    return pos


def _tras_primeras_secciones(html, desde, hasta):
    """Tras una o dos secciones, en el primer tercio. Nunca al final del texto."""
    zona = html[desde:hasta]
    h2s = list(re.finditer(r'<h2\b', zona))
    if len(h2s) >= 2:
        # Tras la primera sección. Si esa sección casi no tiene texto, se espera a la segunda.
        corte = 1
        previo = re.sub(r'<[^>]+>', ' ', zona[:h2s[1].start()])
        previo = re.sub(r'\s+', ' ', previo).strip()
        if len(previo) < 280 and len(h2s) >= 3:
            corte = 2
        return desde + h2s[corte].start()
    utiles = parrafos_utiles(html, desde, hasta)
    if len(utiles) >= 3:
        indice = max(1, min(len(utiles) // 3, len(utiles) - 2))
        return desde + utiles[indice].end()
    if utiles:
        return desde + utiles[min(1, len(utiles) - 1)].end()
    if h2s:
        return desde + h2s[0].start()
    return None


def punto_tercio(html):
    """Hueco de Adsterra: arriba, después del primer bloque o de una o dos secciones."""
    main = re.search(r'<main\b[^>]*>', html)
    if not main:
        return None
    inicio = main.end()
    fin = html.find('</main>', inicio)
    if fin < 0:
        return None
    zona = html[inicio:fin]
    calculadora = re.search(r'<section class="gr-calculator-intro\b[\s\S]*?</section>', zona)
    if calculadora:
        return inicio + calculadora.end()
    cuerpo = zona.find('<div class="panel prose post-body">')
    if cuerpo >= 0:
        desde = inicio + cuerpo + len('<div class="panel prose post-body">')
        return _tras_primeras_secciones(html, desde, fin)
    if 'class="pcard"' in zona:
        tarjetas = list(re.finditer(r'</article>', zona))
        if len(tarjetas) >= 2:
            return inicio + tarjetas[1].end()
        if tarjetas:
            return inicio + tarjetas[0].end()
    return _tras_primeras_secciones(html, inicio, fin)


def punto_medio(html):
    cuerpo = html.find('<div class="panel prose post-body">')
    main = re.search(r'<main\b[^>]*>', html)
    if not main:
        return None
    desde = cuerpo + len('<div class="panel prose post-body">') if cuerpo >= 0 else main.end()
    hasta = html.find('</main>', desde)
    if hasta < 0:
        return None
    utiles = parrafos_utiles(html, desde, hasta)
    if len(utiles) < 3:
        return None
    return desde + utiles[2].end()


def punto_infeed(html):
    main = re.search(r'<main\b[^>]*>', html)
    if not main:
        return None
    inicio = main.end()
    fin = html.find('</main>', inicio)
    if fin < 0:
        return None
    articulos = [inicio + m.end() for m in re.finditer(r'</article>', html[inicio:fin])]
    if len(articulos) >= 3:
        return articulos[2]
    if len(articulos) >= 2:
        return articulos[1]
    tarjetas = list(re.finditer(r'<a class="gr-path"[^>]*>[\s\S]*?</a>', html[inicio:fin]))
    if len(tarjetas) >= 3:
        return inicio + tarjetas[2].end()
    return None


def punto_cierre(html):
    relacionados = html.find('<section class="post-relacionados">')
    if relacionados >= 0:
        return relacionados
    fin = html.rfind('</main>')
    return fin if fin >= 0 else None


def insertar_en(html, pos, bloque):
    if pos is None or not bloque:
        return html
    return html[:pos] + "\n" + bloque + html[pos:]


def marcar_lateral(html, activar):
    """Añade o quita con-lateral en <main> una sola vez, aunque ya estuviera repetida."""
    def sustituir(coincidencia):
        etiqueta = coincidencia.group(0)
        clases = re.search(r'\sclass="([^"]*)"', etiqueta)
        otras = []
        if clases:
            otras = [c for c in clases.group(1).split() if c and c != "con-lateral"]
            etiqueta = etiqueta[:clases.start()] + etiqueta[clases.end():]
        if activar:
            otras.insert(0, "con-lateral")
        if otras:
            etiqueta = etiqueta[:-1] + ' class="' + " ".join(otras) + '">'
        return etiqueta
    return re.sub(r'<main\b[^>]*>', sustituir, html, count=1)


def asegurar_script_banners(html, rel):
    if "</body>" not in html:
        return html
    raiz = raiz_de(rel)
    if "js/registro-banners.js" not in html:
        html = html.replace("</body>", f'<script defer src="{raiz}js/registro-banners.js?v={VERSION_BANNERS}"></script>\n</body>', 1)
    html = re.sub(r'<script[^>]*src="[^"\n]*js/ofertas.js[^>]*></script>\n?', '', html)
    if "js/ofertas.js" not in html:
        html = re.sub(r'(<script[^>]*src="[^"\n]*js/registro-banners.js[^>]*>)', lambda m: f'<script defer src="{raiz}js/ofertas.js?v={VERSION_BANNERS}"></script>\n' + m.group(1), html, count=1)
    if "css/ofertas.css" not in html:
        html = html.replace("</head>", f'<link rel="stylesheet" href="{raiz}css/ofertas.css?v=20261112">\n</head>', 1)
    return poner_version(html)


def colocar_banners(rel, html, raiz, post=None):
    """Guía compacta tras el título. Adsterra va en el primer tercio, en el flujo.

    La franja que seguía al lector no se publica. El hueco data-anuncio-tercio
    lo rellena js/app.js solo con consentimiento. El enlace de Amazon, si toca,
    queda al final y también quieto.
    """
    if post and post.get("sin_promociones"):
        return quitar_promociones_articulo(html)
    if post and post.get("slug") == "por-que-mis-gallinas-no-ponen-huevos":
        return quitar_banners(html)
    if not pagina_con_banner(rel) or "</main>" not in html:
        return html
    html = quitar_banners(html)
    clave, amazon_tema = ebook_y_amazon(rel, post, html)
    tag = ""  # Escaparate en pausa; se conservan solo las guías propias.
    raiz_url = raiz_de(rel)
    recursos = bool(post and RECURSOS_ARTICULO.get(post.get("slug") or ""))

    def grupo(bloque):
        return f'<div class="anuncios-arriba" data-anuncios-arriba>\n{bloque}\n</div>'

    cortes = []
    arriba = punto_franja(html)
    if arriba is not None:
        # Conservar el marcado compartido de los artículos y la paginación del blog.
        blog = rel.startswith("blog/")
        # Si la portada ya prioriza su foto, la miniatura puede cargar sin competir con ella.
        foto_previa = re.search(r'<img\b[^>]*\bfetchpriority="high"', html[:arriba])
        compacto = html_banner_estatico(
            raiz_url, clave, None, "", puesto="compacto",
            prioritaria=blog or not foto_previa, alto=469 if blog else None)
        cortes.append((arriba, grupo(compacto)))
    tercio = punto_tercio(html)
    if tercio is not None:
        cortes.append((tercio, '<div class="anuncio-tercio" data-anuncio-tercio></div>'))
    if rel == "index.html":
        _titulo, href = EBOOK_POR_CLAVE[clave]
        carrusel = html_banner(raiz_url, clave, amazon_tema, tag, precio_catalogo(raiz, href))
        if "<!-- inicio-ofertas -->" in html:
            marca = html.find("<!-- inicio-ofertas -->")
            cortes.append((marca + len("<!-- inicio-ofertas -->"), "\n" + carrusel))
        elif arriba is not None:
            cortes.append((arriba, carrusel))
        html = _volcar_cortes(html, cortes)
        return asegurar_script_banners(marcar_lateral(html, False), rel)
    if tag and amazon_tema and not es_listado(rel) and not recursos:
        cortes.append((punto_cierre(html), html_banner_amazon(amazon_tema, tag, "cierre")))
    html = _volcar_cortes(html, cortes)
    return asegurar_script_banners(marcar_lateral(html, False), rel)


def _volcar_cortes(html, cortes):
    """Inserta de atrás hacia adelante para que los desplazamientos no se pisen."""
    grupos = {}
    orden = []
    for pos, bloque in cortes:
        if pos is None or not bloque:
            continue
        if pos not in grupos:
            orden.append(pos)
            grupos[pos] = []
        grupos[pos].append(bloque.strip())
    for pos in sorted(orden, reverse=True):
        html = insertar_en(html, pos, "\n".join(grupos[pos]))
    return html


def url_post(slug):
    return "/blog/" + slug + ".html"


def render_credito(texto, origen):
    """«Foto: autor, licencia» con enlaces Markdown. Las URLs pueden llevar paréntesis."""
    if not isinstance(texto, str) or not texto.strip():
        raise Fallo(f"{origen}: imagen_credito tiene que ser un texto.")
    if marca_reservada(texto):
        raise Fallo(f"{origen}: imagen_credito lleva una marca reservada. Quítale las arrobas dobles.")
    partes = []
    sueltos = []
    i = 0
    n = len(texto)
    while i < n:
        if texto[i] == "[":
            fin_txt = texto.find("]", i + 1)
            if fin_txt != -1 and fin_txt + 1 < n and texto[fin_txt + 1] == "(":
                j = fin_txt + 2
                depth = 1
                while j < n and depth:
                    if texto[j] == "(":
                        depth += 1
                    elif texto[j] == ")":
                        depth -= 1
                    j += 1
                if depth == 0:
                    visible = texto[i + 1:fin_txt]
                    url = url_licencia_directa(texto[fin_txt + 2:j - 1].strip())
                    if (not visible.strip() or any(c.isspace() for c in url)
                            or enlace_rechazado(url) or not url.startswith("https://")):
                        raise Fallo(f"{origen}: imagen_credito tiene un enlace que no vale.")
                    if texto_prohibido(visible) or texto_prohibido(url) or VOCABULARIO.search(visible):
                        raise Fallo(f"{origen}: imagen_credito nombra eBay, Mercado Libre, campid, «pollo de carne» o «broiler».")
                    bajo = url.lower()
                    rel = "license noopener" if ("creativecommons.org" in bajo or "/template:pd-" in bajo) else "noopener"
                    partes.append(f'<a href="{esc(url)}" rel="{rel}" target="_blank">{esc(visible)}</a>')
                    i = j
                    continue
        partes.append(esc(texto[i]))
        sueltos.append(texto[i])
        i += 1
    plano = "".join(sueltos)
    if texto_prohibido(plano) or VOCABULARIO.search(plano):
        raise Fallo(f"{origen}: imagen_credito nombra eBay, Mercado Libre, campid, «pollo de carne» o «broiler».")
    return "".join(partes)


SIZES_ARTICULO = "(max-width: 720px) 100vw, 672px"
# Las tarjetas diferidas de categorías siguen las columnas de .pgrid en estilo.css.
SIZES_CATEGORIA = "auto, (min-width: 980px) 364px, (min-width: 640px) 50vw, 100vw"


def attrs_srcset(raiz, post, *, sizes=SIZES_ARTICULO):
    chica = post.get("imagen_800") or ""
    if not chica:
        return ""
    return (f' srcset="{esc(raiz + chica)} 800w, {esc(raiz + post["imagen"])} 1200w"'
            f' sizes="{esc(sizes)}"')


def tarjeta(post, raiz, *, sizes=SIZES_ARTICULO, en_categoria=False):
    href = url_post(post["slug"])
    titulo = esc(post["titulo"])
    etiqueta = f' aria-label="{titulo}"' if en_categoria else ""
    detalle = f'<span class="sr"> «{titulo}»</span>' if en_categoria else ""
    return f'''<article class="pcard">
<a class="pcard-media post-media" href="{esc(href)}"{etiqueta}><img src="{esc(raiz + post["imagen"])}" alt="{esc(post["imagen_alt"])}"{attrs_srcset(raiz, post, sizes=sizes)} width="1200" height="675" loading="lazy" decoding="async"></a>
<div class="pcard-body">
<p class="pcard-cat">{esc(CATS[post["categoria"]]["nombre"])}</p>
<h3><a href="{esc(href)}">{titulo}</a></h3>
<p class="post-meta">{("Basado en la lección " + esc(post["leccion"].upper()) + " · ") if post["leccion"] else ""}Lectura aprox. {minutos_lectura(post["html"])} min</p>
<p>{esc(post["descripcion"])}</p>
<a class="post-more" href="{esc(href)}">Leer artículo{detalle} →</a>
</div>
</article>'''


def categorias_nav(actual, posts=None):
    enlaces = ['<a href="/blog/"' + (' aria-current="page"' if actual == "" else "") + '>Todos</a>']
    prioridad = ("engorde", "ponedoras", "codornices")
    for clave in (*prioridad, *(c for c in CATS if c not in prioridad)):
        meta = CATS[clave]
        cantidad = None if posts is None else sum(p["categoria"] == clave for p in posts)
        if cantidad == 0:
            continue
        total = "" if cantidad is None else f" ({cantidad})"
        marca = ' aria-current="page"' if actual == clave else ""
        enlaces.append(f'<a href="/blog/{esc(meta["slug"])}.html"{marca}>{esc(meta["nombre"])}{total}</a>')
    return '<nav class="cats" aria-label="Categorías del blog">\n' + "\n".join(enlaces) + "\n</nav>"


def bloque_guias(raiz):
    piezas = []
    for clave in ("empezar", "espacio", "incubadora"):
        href, titulo, texto = GUIAS[clave]
        piezas.append(f"<article><h2><a href=\"{esc(raiz + href)}\">{esc(titulo)}</a></h2><p>{esc(texto)}</p></article>")
    return ("<section class=\"blog-guias\">\n<p class=\"kicker\">Para empezar</p>\n<h2>Elige tu siguiente paso</h2>\n"
            "<p>Si empiezas desde cero, compara las actividades. Si ya tienes aves, revisa el espacio o prepara tu próxima incubación.</p>\n<div class=\"guia-list\">\n"
            + "\n".join(piezas) + "\n</div>\n</section>")


def bloque_curso(raiz):
    return ("<section class=\"panel\">\n<h2>¿Quieres aprenderlo con vídeo?</h2>\n"
            "<p>El curso es gratis y va paso a paso.</p>\n"
            f"<p><a class=\"btn gold\" href=\"{esc(raiz)}curso.html\">Empezar el curso gratis</a></p>\n</section>")


def relacionados(post, publicados):
    # Un artículo noindex (borrador visible o ficha retirada) no sale en relacionados.
    publicados = [p for p in publicados if not p.get("noindex") and p.get("publicar", True)]
    por_slug = {p["slug"]: p for p in publicados}
    elegidos = []
    vistos = {post["slug"]}
    for slug in post.get("relacionados") or []:
        otro = por_slug.get(slug)
        if otro and otro["slug"] not in vistos:
            elegidos.append(otro)
            vistos.add(otro["slug"])
    if len(elegidos) >= 3:
        return elegidos[:3]
    # Se respetan primero las lecturas escogidas por el editor. En caso de
    # empate, sorted conserva el orden de publicación del listado original.
    especies = set(post.get("especies", []))
    temas = set(post.get("temas", []))

    def afinidad(otro):
        comparte_especie = bool((especies - {"general"}).intersection(otro.get("especies", [])))
        comunes = len(temas.intersection(otro.get("temas", [])))
        misma_categoria = otro["categoria"] == post["categoria"]
        mismo_nivel = bool(post.get("nivel")) and post["nivel"] == otro.get("nivel")
        return 5 * comparte_especie + 4 * comunes + 3 * misma_categoria + mismo_nivel

    candidatos = (p for p in publicados if p["slug"] not in vistos)
    return elegidos + sorted(candidatos, key=afinidad, reverse=True)[:3 - len(elegidos)]


RECURSOS_ARTICULO = {
    "alimentacion-gallinas-ponedoras": "<aside data-recursos-granja aria-label=\"Recursos relacionados\"><div data-fichas><p data-ficha><small>Ebook de Granja Rentable</small><br><a href=\"../ebooks/\">Cómo elegir el pienso</a></p><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B00TXW0UQK?tag=granjarentabl-20\">Comedero de pedal Grandpa’s Feeders Standard</a><br><small>Podemos recibir una comisión por la compra.</small></p><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B089XZVZMP?tag=granjarentabl-20\">Copas de bebedero Lil’Clucker</a><br><small>Podemos recibir una comisión por la compra.</small></p></div><div data-controles hidden><button type=\"button\" data-otra>Ver otro recurso</button> <button type=\"button\" data-pausa>Pausar</button></div></aside>",
    "agua-gallinas-ponedoras": "<aside data-recursos-granja aria-label=\"Recursos relacionados\"><div data-fichas><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B089XZVZMP?tag=granjarentabl-20\">Copas de bebedero Lil’Clucker</a><br><small>Podemos recibir una comisión por la compra.</small></p><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B00TXW0UQK?tag=granjarentabl-20\">Comedero de pedal Grandpa’s Feeders Standard</a><br><small>Podemos recibir una comisión por la compra.</small></p></div><div data-controles hidden><button type=\"button\" data-otra>Ver otro recurso</button> <button type=\"button\" data-pausa>Pausar</button></div></aside>",
    "criar-pollitos-30-dias": "<aside data-recursos-granja aria-label=\"Recursos relacionados\"><div data-fichas><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B07NJZM1F5?tag=granjarentabl-20\">Placa de calor Brinsea EcoGlow 600</a><br><small>Podemos recibir una comisión por la compra.</small></p><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B089XZVZMP?tag=granjarentabl-20\">Copas de bebedero Lil’Clucker</a><br><small>Podemos recibir una comisión por la compra.</small></p></div><div data-controles hidden><button type=\"button\" data-otra>Ver otro recurso</button> <button type=\"button\" data-pausa>Pausar</button></div></aside>",
    "como-elegir-incubadora": "<aside data-recursos-granja aria-label=\"Recursos relacionados\"><div data-fichas><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B0793HHZ1L?tag=granjarentabl-20\">Incubadora Nurture Right 360</a><br><small>Podemos recibir una comisión por la compra.</small></p><p data-ficha><small>Amazon.com · Enlace de afiliado</small><br><a rel=\"sponsored nofollow noopener\" target=\"_blank\" href=\"https://www.amazon.com/dp/B07NJZM1F5?tag=granjarentabl-20\">Placa de calor Brinsea EcoGlow 600</a><br><small>Podemos recibir una comisión por la compra.</small></p></div><div data-controles hidden><button type=\"button\" data-otra>Ver otro recurso</button> <button type=\"button\" data-pausa>Pausar</button></div></aside>"
}


def texto_visible(html):
    return unescape(re.sub(r"<[^>]+>", " ", html))


def minutos_lectura(html):
    return max(1, (len(texto_visible(html).split()) + 199) // 200)


def indice_articulo(html, *, abierto=True):
    """Anclas estables y únicas; el índice funciona también sin JavaScript."""
    entradas = []
    usados = set(re.findall(r'\bid="([^"]+)"', html))
    def encabezado(m):
        nivel, contenido = m.groups()
        texto = " ".join(texto_visible(contenido).split())
        simple = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
        base = "apartado-" + (re.sub(r"[^a-z0-9]+", "-", simple.lower()).strip("-") or "tema")
        ancla = base
        n = 2
        while ancla in usados:
            ancla = f"{base}-{n}"
            n += 1
        usados.add(ancla)
        entradas.append((nivel, texto, ancla))
        return f'<h{nivel} id="{ancla}" tabindex="-1">{contenido}</h{nivel}>'
    cuerpo = re.sub(r"<h([23])>(.*?)</h\1>", encabezado, html, flags=re.S)
    if len(entradas) < 2:
        return cuerpo, ""
    enlaces = "".join(f'<li class="post-indice-nivel-{nivel}"><a href="#{ancla}">{esc(texto)}</a></li>'
                      for nivel, texto, ancla in entradas)
    estado = " open" if abierto else ""
    indice = (f'<details class="post-indice"{estado}><summary>En este artículo</summary>'
              '<nav aria-label="Apartados del artículo"><ol>' + enlaces + '</ol></nav></details>')
    return cuerpo, indice


# Un cierre por tema en los artículos que ya venden pienso, incubadora, Premium o la membresía.
# No sustituye la guía gratuita: se añade delante para no mandar solo a «Guía para empezar».
CIERRES_TEMA = {
    "alimentacion-gallinas-ponedoras": (
        "Sigue con la guía de las ponedoras",
        "El artículo explica el manejo del pienso. El PDF «Alimenta bien a tus ponedoras» ordena raciones y errores frecuentes. Cuesta 3,00 USD y el cargo sigue en dólares.",
        "ebooks/#alimenta-ponedoras",
        "Ver la guía de alimentación",
    ),
    "leer-etiqueta-pienso-aves": (
        "Elige el saco con una guía",
        "Para comparar etiquetas con calma, el PDF «Cómo elegir el pienso» sigue en la ficha. Cuesta 3,00 USD y el cargo sigue en dólares.",
        "ebooks/#pienso-elegir",
        "Ver cómo elegir el pienso",
    ),
    "pienso-iniciador-pollitos": (
        "El pienso de arranque, en PDF",
        "Para el primer saco de los pollitos, «Cómo elegir el pienso» ayuda a leer la fase y el destino. Cuesta 3,00 USD y el cargo sigue en dólares.",
        "ebooks/#pienso-elegir",
        "Ver cómo elegir el pienso",
    ),
    "alimento-casero-vs-balanceado": (
        "Si vas a mezclar el pienso",
        "El artículo compara casero y balanceado. El PDF «Haz tu propio pienso» detalla ingredientes y preparación. No promete una conversión ni un peso. Cuesta 3,00 USD y el cargo sigue en dólares.",
        "ebooks/#pienso-hacer",
        "Ver cómo hacer tu propio pienso",
    ),
    "reducir-desperdicio-pienso": (
        "Ajusta la ración, no solo el comedero",
        "Si ya mediste el desperdicio, «Alimenta bien a tus ponedoras» ordena cuánto pienso ofrecer y cómo. Cuesta 3,00 USD y el cargo sigue en dólares.",
        "ebooks/#alimenta-ponedoras",
        "Ver la guía de alimentación",
    ),
    "como-elegir-incubadora": (
        "La incubadora de la lección",
        "Capacidad, volteo y control de temperatura y humedad se repasan en la lección L03, con el tipo de máquina que encaja según la tanda y el presupuesto.",
        "lecciones/l03.html",
        "Ir a la lección de la incubadora",
    ),
    "temperatura-humedad-incubar": (
        "Repasa la lección de la incubadora",
        "Temperatura y humedad se aplican en la máquina que ya tengas. La lección L03 resume qué tipo encaja según la tanda y el presupuesto.",
        "lecciones/l03.html",
        "Ir a la lección de la incubadora",
    ),
    "por-que-no-nacen-errores-incubacion": (
        "Revisa la máquina y la tanda",
        "Si los nacimientos fallan, la lección L03 repasa capacidad, volteo y qué huevos sacar. No sustituye las instrucciones del fabricante.",
        "lecciones/l03.html",
        "Ir a la lección de la incubadora",
    ),
    "gallina-clueca-vs-incubadora": (
        "Si te decides por la máquina",
        "La comparación no elige por ti. La lección L03 dice qué incubadora encaja con la tanda que de verdad vas a hacer.",
        "lecciones/l03.html",
        "Ir a la lección de la incubadora",
    ),
    "incubacion-dia-a-dia": (
        "La lección que acompaña estos días",
        "El día a día de la tanda está en la lección L03: qué máquina hace falta y qué revisar antes de cargar los huevos.",
        "lecciones/l03.html",
        "Ir a la lección de la incubadora",
    ),
    "negocio-venta-pollitos-genetica": (
        "Vídeos de genética para miembros",
        "La membresía de 2,99 € al mes incluye vídeos exclusivos, como el de genética de ponedoras. Se contrata en YouTube, con «Hazte miembro», o con la suscripción de la página de Facebook.",
        "https://www.youtube.com/@GranjaRentable/join",
        "Hazte miembro en YouTube",
    ),
}


def html_cierre(slug, raiz):
    dato = CIERRES_TEMA.get(slug)
    if not dato:
        return ""
    titulo, texto, href, boton = dato
    if "amazon.com" in href:
        attrs = ' rel="sponsored nofollow noopener" target="_blank"'
    elif href.startswith("http"):
        attrs = ' rel="noopener" target="_blank"'
    else:
        attrs = ""
        href = raiz + href
    return (
        '<aside class="gr-cierre" aria-label="' + esc(titulo) + '">'
        "<h2>" + esc(titulo) + "</h2>"
        "<p>" + esc(texto) + "</p>"
        '<p><a class="btn gold" href="' + esc(href) + '"' + attrs + ">" + esc(boton) + "</a></p>"
        "</aside>\n"
    )


def html_fuentes(fuentes):
    """Conserva las notas en prosa y separa las referencias enlazadas."""
    if not fuentes:
        return ""
    nota = " ".join(fuentes)
    if "](" not in nota:
        # «Fuentes primarias enlazadas…» ya introduce su propia explicación.
        prefijo = re.match(r"^Fuentes\b:?", nota, re.I)
        if prefijo:
            return ('<p class="fuentes"><strong>' + esc(prefijo[0]) + '</strong>'
                    + esc(nota[prefijo.end():]) + '</p>')
        return '<p class="fuentes"><strong>Fuentes:</strong> ' + esc(nota) + '</p>'

    def referencia(texto):
        # Solo convertir referencias HTTPS o páginas del blog. El resto sigue
        # siendo texto escapado, incluso si contiene marcado HTML.
        partes = []
        pos = 0
        for match in re.finditer(r"\[([^\[\]]+)\]\(([^()\s]+(?:\([^()\s]*\)[^()\s]*)*)\)", texto):
            etiqueta, url = match.groups()
            externa = url.startswith("https://") and host_de(url)
            interna = re.fullmatch(r"[a-z0-9-]+\.html(?:#[\w-]+)?", url)
            if not (externa or interna) or enlace_rechazado(url):
                continue
            partes.append(esc(texto[pos:match.start()]))
            partes.append(enlace(etiqueta, url, "fuentes", []))
            pos = match.end()
        partes.append(esc(texto[pos:]))
        return "".join(partes)

    items = "".join("<li>" + referencia(f) + "</li>" for f in fuentes)
    return ('<section class="fuentes" aria-labelledby="fuentes-articulo">'
            '<h2 id="fuentes-articulo">Fuentes</h2><ul>' + items + '</ul></section>')


def html_post(post, publicados, catalogo, raiz_sitio, activo):
    if post["slug"] == "por-que-mis-gallinas-no-ponen-huevos":
        activo = False
    raiz = "../"
    migas = ('<nav class="crumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> › '
             f'<a href="/blog/">Artículos</a> › '
             f'<a href="{esc(CATS[post["categoria"]]["slug"])}.html">{esc(CATS[post["categoria"]]["nombre"])}</a> › '
             f'<span aria-current="page">{esc(post["titulo"])}</span></nav>')
    meta = fecha_larga(post["fecha"]) + " · " + esc(post.get("autor") or AUTOR)
    meta += f' · Lectura aprox.: {minutos_lectura(post["html"])} min'
    if post.get("nivel"):
        meta += " · " + esc(NIVELES[post["nivel"]])
    if post["actualizado"] != post["fecha"]:
        meta += " · Revisado el " + fecha_larga(post["actualizado"])
    if post["leccion"]:
        meta += f' · Basado en la lección <a href="{raiz}lecciones/{esc(post["leccion"])}.html">{esc(post["leccion"].upper())}</a>'
    nota = (f'<p class="post-meta">El <a href="{raiz}quienes-somos.html#equipo-editorial">Equipo editorial de Granja Rentable</a> '
            'revisa el texto con las fuentes citadas. No es un diagnóstico veterinario.</p>')
    respuesta = post.get("respuesta", "")
    entrada = f'<p class="post-respuesta">{esc(respuesta)}</p>\n' if respuesta else ""
    cabeza = (f'<header class="page-hero post-head">\n{migas}\n'
              f'<p class="kicker">{esc(CATS[post["categoria"]]["nombre"])}</p>\n'
              f'<h1>{esc(post["titulo"])}</h1>\n{entrada}<p class="post-meta">{meta}</p>\n{nota}\n</header>')
    credito = ""
    if post.get("imagen_credito_html"):
        credito = f'<figcaption>{post["imagen_credito_html"]}</figcaption>'
    foto = (f'<figure class="post-foto"><img src="{esc(raiz + post["imagen"])}" alt="{esc(post["imagen_alt"])}"'
            f'{attrs_srcset(raiz, post)} width="1200" height="675">{credito}</figure>')
    guia_href, guia_titulo, _ = GUIAS[post["guia"]]
    guia = (f'<p>La guía fija de este tema es <a href="{raiz}{esc(guia_href)}">{esc(guia_titulo)}</a>.</p>')
    fuentes = html_fuentes(post["fuentes"])
    red = ""
    if post["red"]:
        red = ('<p class="post-meta">Este texto sale de <a href="' + esc(post["red"])
               + '" rel="noopener nofollow" target="_blank">la publicación en redes</a>.</p>')
    video = ""
    if post["video"]:
        titulo = post.get("video_titulo")
        atributo = f' data-yt-title="{esc(titulo)}"' if titulo else ""
        video = (f'<h2>Vídeo</h2>\n<button class="yt-facade" type="button" data-yt="{esc(post["video"])}"{atributo}>'
                 'Ver el vídeo (se carga al pulsar)</button>')
    cajas = []
    if post["leccion"]:
        nombre = titulo_leccion(raiz_sitio, post["leccion"]) or post["leccion"].upper()
        cajas.append('<section class="panel">\n<h3>Aprende la lección completa</h3>\n'
                     f'<p>{esc(nombre if nombre.endswith(".") else nombre + ".")} Es gratis.</p>\n'
                     f'<a class="btn gold" href="{raiz}lecciones/{esc(post["leccion"])}.html">Ver la lección {esc(post["leccion"].upper())}</a>\n'
                     '</section>')
    # El campo producto se sigue validando, pero ya no se pinta.
    cta = ""
    if cajas:
        cta = '<div class="post-cta">\n' + "\n".join(cajas) + "\n</div>"
    cerca = relacionados(post, publicados)
    bloque_cerca = ""
    if cerca:
        bloque_cerca = ('<section class="post-relacionados">\n<p class="kicker">Sigue leyendo</p>\n<h2>Artículos relacionados</h2>\n<div class="pgrid">\n'
                        + "\n".join(tarjeta(p, raiz) for p in cerca) + "\n</div>\n</section>")
    recursos = RECURSOS_ARTICULO.get(post["slug"], "")
    if recursos:
        recursos += '<script defer src="../js/recursos-articulo.js"></script>'
    cierre = html_cierre(post["slug"], raiz)
    cuerpo, indice = indice_articulo(post["html"], abierto=not respuesta)
    controles = ('<div class="post-acciones" data-post-acciones hidden>'
                 '<button class="btn sec" type="button" data-post-copiar>Copiar enlace</button>'
                 '<button class="btn sec" type="button" data-post-imprimir>Imprimir artículo</button>'
                 '<span role="status" aria-live="polite" data-post-estado></span></div>')
    return (cabeza + "\n" + anuncio("banner", activo) + "\n" + foto + "\n"
            + controles + "\n" + indice + '\n<div class="panel prose post-body">\n' + cuerpo + "\n" + video + "\n" + recursos + "\n" + cierre + guia + "\n" + red + "\n" + fuentes
            + '\n<p class="post-volver"><a href="#contenido">Volver al inicio del artículo ↑</a></p>'
            + "\n</div>\n" + cta + "\n" + bloque_cerca + "\n" + anuncio("rect", activo))


def actualizar_portada(html, posts):
    """Las novedades se renuevan en la misma publicación que los artículos."""
    if "<!-- inicio-articulos:inicio -->" not in html:
        return html
    elegidos = [p for p in posts if p.get("publicar") and not p.get("noindex")][:3]
    tarjetas = []
    for p in elegidos:
        tarjetas.append(
            f'<article class="gr-article"><a href="blog/{esc(p["slug"])}.html">'
            f'<img src="{esc(p["imagen"])}" alt="{esc(p["imagen_alt"])}"{attrs_srcset("", p)} '
            'width="1200" height="675" loading="lazy" decoding="async"><div>'
            f'<p class="gr-kicker">{esc(CATS[p["categoria"]]["nombre"])}</p>'
            f'<h3>{esc(p["titulo"])}</h3><p>{esc(p["descripcion"])}</p>'
            f'<span class="gr-card-link">Leer · {minutos_lectura(p["html"])} min aprox. →</span>'
            '</div></a></article>')
    bloque = ""
    if tarjetas:
        bloque = ('<section class="gr-section" aria-labelledby="recientes-titulo">'
                  '<div class="gr-section-head"><div><p class="gr-kicker">SIGUE APRENDIENDO</p>'
                  '<h2 id="recientes-titulo">Últimos artículos</h2></div>'
                  '<a href="blog/">Ver todos los artículos →</a></div>'
                  '<div class="gr-articles">' + "".join(tarjetas) + '</div></section>')
    return re.sub(r'<!-- inicio-articulos:inicio -->.*?<!-- inicio-articulos:fin -->',
                  lambda _: '<!-- inicio-articulos:inicio -->\n' + bloque + '\n<!-- inicio-articulos:fin -->',
                  html, count=1, flags=re.S)


# ---------------------------------------------------------------------------
# Noticias diarias (_noticias/). Mismo flujo que Artículos: el texto vive en
# Markdown con fecha en el nombre, no sale mientras ponga borrador: true y
# sin imagen no se publica. Cómo se escribe una: blog/NOTICIAS.md.
# ---------------------------------------------------------------------------

TEXTO_NOTICIAS = (
    "Cada día, la actualidad avícola que le importa al pequeño criador: precios y mercado, "
    "sanidad, normativa, ferias y concursos de razas en España y Latinoamérica, "
    "contada en corto y con su imagen."
)
DESCRIPCION_NOTICIAS = (
    "Noticias de avicultura del día para pequeños criadores: precios, sanidad, "
    "normativa, ferias y razas en España y Latinoamérica."
)


def normalizar_noticia(raiz, ruta, datos, cuerpo, origen, incluir_borradores):
    nombre = ruta.stem
    coincidencia = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-(.+)", nombre)
    if not coincidencia:
        raise Fallo(f"{origen}: el nombre tiene que empezar por la fecha (AAAA-MM-DD-titulo.md).")
    slug = coincidencia.group(2)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug == "index":
        raise Fallo(f"{origen}: el nombre del archivo no vale como dirección ({slug}).")
    titulo = campo(datos, "titulo")
    if not titulo:
        raise Fallo(f"{origen}: falta el titulo.")
    titulo_seo = campo(datos, "titulo_seo") or titulo
    descripcion = campo(datos, "descripcion")
    if not descripcion:
        raise Fallo(f"{origen}: falta la descripcion.")
    exigir_largo(titulo, MAX_TITULO, origen, "el titulo")
    exigir_largo(titulo_seo, MAX_TITULO, origen, "el titulo_seo")
    exigir_largo(descripcion, MAX_DESCRIPCION, origen, "la descripcion")
    exigir_limpio(titulo, origen, "el titulo")
    exigir_limpio(titulo_seo, origen, "el titulo_seo")
    exigir_limpio(descripcion, origen, "la descripcion")
    if "fecha" not in datos or not str(datos.get("fecha", "")).strip():
        raise Fallo(f"{origen}: falta la fecha.")
    fecha = a_fecha(datos["fecha"], origen, "fecha")
    actualizado = fecha
    if str(datos.get("actualizado", "")).strip():
        actualizado = a_fecha(datos["actualizado"], origen, "actualizado")
    if "borrador" in datos and str(datos.get("borrador", "")).strip() != "":
        borrador = a_bool(datos["borrador"], origen, "borrador")
    else:
        borrador = True
    fuentes = datos.get("fuentes", "")
    if fuentes == "":
        fuentes = []
    if not isinstance(fuentes, list) or not all(isinstance(x, str) and x.strip() for x in fuentes):
        raise Fallo(f"{origen}: fuentes es una lista de textos.")
    for fuente in fuentes:
        exigir_limpio(fuente, origen, "fuentes")
    imagen = campo(datos, "imagen")
    imagen_og = campo(datos, "imagen_og")
    imagen_alt = campo(datos, "imagen_alt")
    exigir_limpio(imagen_alt, origen, "imagen_alt")
    se_publica = (not borrador) or incluir_borradores
    if imagen or se_publica:
        if not imagen:
            raise Fallo(f"{origen}: sin imagen no se publica. Sube un webp de {ANCHO_FOTO}×{ALTO_FOTO} a img/blog/ (nombre noticia-…).")
        revisar_imagen(raiz, imagen, ANCHO_FOTO, ALTO_FOTO, origen, "imagen")
        if not imagen_og:
            raise Fallo(f"{origen}: falta imagen_og, el webp de {ANCHO_OG}×{ALTO_OG} para redes.")
        revisar_imagen(raiz, imagen_og, ANCHO_OG, ALTO_OG, origen, "imagen_og")
        if len(imagen_alt) < 20 or re.search(r"\bpendiente\b", imagen_alt.lower()):
            raise Fallo(f"{origen}: imagen_alt tiene que describir la foto (más de unas palabras, nunca «pendiente»).")
    errores_md = []
    html = markdown_a_html(cuerpo, origen, errores_md)
    if errores_md:
        raise Fallo(" ".join(errores_md))
    imagen_800 = ""
    if imagen.endswith(".webp"):
        candidata = imagen[:-5] + "-800.webp"
        if (raiz / candidata).is_file():
            imagen_800 = candidata
    return {
        "origen": origen,
        "slug": slug,
        "titulo": titulo,
        "titulo_seo": titulo_seo,
        "descripcion": descripcion,
        "fecha": fecha,
        "actualizado": actualizado,
        "borrador": borrador,
        "publicar": not borrador,
        "imagen": imagen,
        "imagen_800": imagen_800,
        "imagen_og": imagen_og,
        "imagen_alt": imagen_alt,
        "fuentes": [x.strip() for x in fuentes],
        "html": html,
    }


def cargar_noticias(raiz, incluir_borradores):
    carpeta = raiz / CARPETA_NOTICIAS
    errores, noticias, vistos = [], [], set()
    if not carpeta.is_dir():
        return noticias, errores
    for ruta in sorted(carpeta.glob("*.md")):
        origen = f"{CARPETA_NOTICIAS}/{ruta.name}"
        try:
            datos, cuerpo = parsear_frontmatter(ruta.read_text(encoding="utf-8"), origen)
        except Fallo as exc:
            errores.append(str(exc))
            continue
        except UnicodeError:
            errores.append(f"{origen}: el archivo no está en UTF-8.")
            continue
        try:
            noticia = normalizar_noticia(raiz, ruta, datos, cuerpo, origen, incluir_borradores)
        except Fallo as exc:
            errores.append(str(exc))
            continue
        if noticia["slug"] in vistos:
            errores.append(f"{origen}: ya hay otra noticia con la dirección {noticia['slug']}.")
            continue
        vistos.add(noticia["slug"])
        noticias.append(noticia)
    noticias.sort(key=lambda n: (n["fecha"], n["slug"]), reverse=True)
    return noticias, errores


def url_noticia(slug):
    return "/noticias/" + slug + ".html"


def tarjeta_noticia(noticia, raiz, *, sizes=SIZES_ARTICULO, primera=False):
    carga = "eager" if primera else "lazy"
    href = url_noticia(noticia["slug"])
    titulo = esc(noticia["titulo"])
    return f'''<article class="pcard">
<a class="pcard-media post-media" href="{esc(href)}" aria-label="{titulo}"><img src="{esc(raiz + noticia["imagen"])}" alt="{esc(noticia["imagen_alt"])}"{attrs_srcset(raiz, noticia, sizes=sizes)} width="1200" height="675" loading="{carga}" decoding="async"></a>
<div class="pcard-body">
<p class="pcard-cat">{esc(fecha_larga(noticia["fecha"]))}</p>
<h3><a href="{esc(href)}">{titulo}</a></h3>
<p>{esc(noticia["descripcion"])}</p>
<a class="post-more" href="{esc(href)}">Leer la noticia<span class="sr"> «{titulo}»</span> →</a>
</div>
</article>'''


def ld_noticia(noticia, canonical):
    articulo = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": noticia["titulo"],
        "description": noticia["descripcion"],
        "image": SITIO + "/" + noticia["imagen_og"],
        "datePublished": noticia["fecha"].isoformat(),
        "dateModified": noticia["actualizado"].isoformat(),
        "inLanguage": "es-419",
        "author": {"@type": "Person", "name": AUTOR},
        "publisher": {
            "@type": "Organization",
            "name": EDITOR,
            "logo": {"@type": "ImageObject", "url": LOGO},
        },
        "mainEntityOfPage": canonical,
        "articleSection": "Noticias",
    }
    migas = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Noticias", "item": SITIO + "/noticias/"},
            {"@type": "ListItem", "position": 3, "name": noticia["titulo"], "item": canonical},
        ],
    }
    return ('<script type="application/ld+json">' + json_seguro(articulo) + "</script>\n"
            + '<script type="application/ld+json">' + json_seguro(migas) + "</script>")


SECCION_NOTICIAS_GUIA = '''
<h2>Cómo elegimos y contamos las noticias</h2>
<p>Cada noticia que publicamos se apoya en la fuente que enlazamos en el propio texto: comunicados de organismos oficiales, de las administraciones y de medios de comunicación. La contamos en corto, con la imagen que la acompaña, pensando en el pequeño criador que necesita entender qué ha pasado sin leer un informe entero. Los temas que seguimos son los precios y el mercado del huevo y de las aves, la sanidad aviar —con especial atención a los brotes como la gripe aviar—, la normativa y las ayudas, y las ferias y concursos de razas, tanto en España como en Latinoamérica.</p>
<p>Una noticia cuenta lo que ha pasado. El cómo actuar ante esa información se desarrolla aparte, en las guías y los artículos del sitio, que enlazamos desde la propia noticia siempre que existen. Así se separa la actualidad del manejo cotidiano: primero se sabe qué ha ocurrido y, después, se consulta la guía práctica que lo desarrolla paso a paso.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿De dónde sale la información de cada noticia?</h3>
<p>De la fuente que aparece enlazada en la propia noticia: el comunicado, la administración o el medio que publicó el dato. Si quieres comprobar un dato o ampliar algo, ahí tienes el punto de partida.</p>
<h3>¿Cada cuánto se publican las noticias?</h3>
<p>A diario. La página se actualiza con la actualidad del día: lo que ha ocurrido y lo que la gente está buscando en ese momento.</p>
<h3>¿Una noticia sustituye a una guía práctica?</h3>
<p>No. La noticia informa de lo que ha pasado; la guía desarrolla el manejo paso a paso. Son dos piezas distintas y complementarias: una informa y la otra acompaña.</p>
'''


def ld_noticias():
    migas = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Noticias", "item": SITIO + "/noticias/"},
        ],
    }
    return '<script type="application/ld+json">' + json_seguro(migas) + "</script>"


def html_noticia(noticia):
    raiz = "../"
    migas = ('<nav class="crumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> › '
             '<a href="/noticias/">Noticias</a> › '
             f'<span aria-current="page">{esc(noticia["titulo"])}</span></nav>')
    meta = fecha_larga(noticia["fecha"]) + " · " + esc(AUTOR)
    if noticia["actualizado"] != noticia["fecha"]:
        meta += " · Actualizada el " + fecha_larga(noticia["actualizado"])
    nota = (f'<p class="post-meta">El <a href="{raiz}quienes-somos.html#equipo-editorial">Equipo editorial de Granja Rentable</a> '
            'revisa el texto con las fuentes citadas.</p>')
    cabeza = (f'<header class="page-hero post-head">\n{migas}\n'
              f'<p class="kicker">Noticias</p>\n'
              f'<h1>{esc(noticia["titulo"])}</h1>\n<p class="post-meta">{meta}</p>\n{nota}\n</header>')
    foto = (f'<figure class="post-foto"><img src="{esc(raiz + noticia["imagen"])}" alt="{esc(noticia["imagen_alt"])}"'
            f'{attrs_srcset(raiz, noticia)} width="1200" height="675"></figure>')
    fuentes = html_fuentes(noticia["fuentes"])
    return (cabeza + "\n" + foto
            + '\n<div class="panel prose post-body">\n' + noticia["html"] + "\n" + fuentes
            + '\n' + BLOQUE_COMUNIDAD
            + '\n<p class="post-volver"><a href="/noticias/">Volver a Noticias ↑</a></p>'
            + "\n</div>")


def pagina_noticias(noticias, incluir_borradores=False):
    visibles = [n for n in noticias if n["publicar"] or incluir_borradores]
    hero = ('<section class="page-hero">\n'
            '<nav class="crumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> › '
            '<span aria-current="page">Noticias</span></nav>\n'
            '<p class="kicker">Noticias</p>\n<h1>Noticias de avicultura</h1>\n'
            f'<p>{esc(TEXTO_NOTICIAS)}</p>\n'
            '<p>Aquí solo entra lo del día y lo que la gente está buscando: si no es actualidad '
            'o no ayuda a cuidar mejor el gallinero, no se publica.</p>\n</section>')
    if visibles:
        listado = ('<h2>Últimas noticias</h2>\n<div class="pgrid">\n'
                   + "\n".join(tarjeta_noticia(n, "../", primera=i == 0) for i, n in enumerate(visibles)) + "\n</div>")
    else:
        listado = ('<p class="blog-vacio">La redacción está en marcha y la primera noticia llega enseguida. '
                   'Mientras tanto, tienes los <a href="/blog/">artículos</a> y las '
                   '<a href="/guias.html">guías prácticas</a>.</p>')
    return hero + "\n" + listado + "\n" + SECCION_NOTICIAS_GUIA + "\n" + BLOQUE_COMUNIDAD


def actualizar_portada_noticias(html, noticias):
    """El bloque «Noticias de hoy» de la portada se renueva con las noticias."""
    if "<!-- inicio-noticias:inicio -->" not in html:
        return html
    publicadas = [n for n in noticias if n.get("publicar")]
    if publicadas:
        n = publicadas[0]
        tarjeta = (
            f'<article class="gr-article"><a href="noticias/{esc(n["slug"])}.html">'
            f'<img src="{esc(n["imagen"])}" alt="{esc(n["imagen_alt"])}"{attrs_srcset("", n)} '
            'width="1200" height="675" loading="lazy" decoding="async"><div>'
            f'<p class="gr-kicker">{esc(fecha_larga(n["fecha"]))}</p>'
            f'<h3>{esc(n["titulo"])}</h3><p>{esc(n["descripcion"])}</p>'
            '<span class="gr-card-link">Leer la noticia →</span>'
            '</div></a></article>')
        cuerpo = '<div class="gr-articles">' + tarjeta + '</div>'
    else:
        cuerpo = (f'<p>{esc(TEXTO_NOTICIAS)}</p>'
                  '<p><a class="btn gold" href="noticias/">Ver las noticias →</a></p>')
    bloque = ('<section class="gr-section" aria-labelledby="noticias-titulo">'
              '<div class="gr-section-head"><div><p class="gr-kicker">ACTUALIDAD AVÍCOLA</p>'
              '<h2 id="noticias-titulo">Noticias de hoy</h2></div>'
              '<a href="noticias/">Todas las noticias →</a></div>'
              + cuerpo + '</section>')
    return re.sub(r'<!-- inicio-noticias:inicio -->.*?<!-- inicio-noticias:fin -->',
                  lambda _: '<!-- inicio-noticias:inicio -->\n' + bloque + '\n<!-- inicio-noticias:fin -->',
                  html, count=1, flags=re.S)


# Destino si algún texto aún nombra una ficha. Lo físico va a los ebooks.
FICHA_DESTINO = {
    "comedero-tolva": "ebooks/",
    "bebedero-campana": "ebooks/",
    "suplemento": "ebooks/",
    "criadora-calor": "ebooks/",
    "curso-avicultura": "curso.html",
    "ebook-guia-avicultura": "ebooks/",
    "app-pollos-engorde": "app.html",
    "incubadora-24egg-dual": "ebooks/",
    "incubadora-wonegg-48": "ebooks/",
}


def href_producto(raiz, producto):
    return raiz + FICHA_DESTINO.get(producto, "ebooks/")


def repartir_posts(n, por):
    """Si la última página se quedaría con una sola entrada, se junta con la anterior."""
    if n <= 0:
        return [(0, 0)]
    paginas = max(1, (n + por - 1) // por)
    if paginas > 1 and n % por == 1:
        paginas -= 1
    base, extra = divmod(n, paginas)
    cortes = []
    i = 0
    for p in range(paginas):
        t = base + (1 if p < extra else 0)
        cortes.append((i, i + t))
        i += t
    return cortes


def listado(posts, pagina, cortes):
    inicio, fin = cortes[pagina - 1]
    corte = posts[inicio:fin]
    total_paginas = len(cortes)
    if not corte:
        return '<p class="blog-vacio">Todavía no hay artículos publicados. Cada texto se revisa antes de salir aquí.</p>'
    html = (f'<h2>Artículos por fecha · Página {pagina} de {total_paginas}</h2>\n'
            '<div class="pgrid">\n' + "\n".join(tarjeta(p, "../") for p in corte) + "\n</div>")
    if total_paginas > 1:
        enlaces = []
        if pagina > 1:
            anterior = "/blog/" if pagina == 2 else f"/blog/pagina-{pagina - 1}.html"
            enlaces.append(f'<a class="btn sec" href="{anterior}">Más recientes</a>')
        if pagina < total_paginas:
            enlaces.append(f'<a class="btn sec" href="/blog/pagina-{pagina + 1}.html">Más antiguos</a>')
        html += '\n<p class="split">' + " ".join(enlaces) + "</p>"
    return html


def envolver(shell, rel, titulo, descripcion, canonical, robots, og_type, og_image, og_alt, extra, contenido, menu_html, pie_html):
    raiz = raiz_de(rel)
    menu = menu_listo(menu_html, raiz, clave_nav(rel))
    pie = pie_html.replace("@@RAIZ@@", raiz)
    pagina = MARCA_PAGINA + "\n" + shell
    cambios = {
        "@@MENU@@": menu,
        "@@PIE@@": pie,
        "@@RAIZ@@": raiz,
        "@@TITULO@@": esc(titulo),
        "@@DESCRIPCION@@": esc(descripcion),
        "@@CANONICAL@@": esc(canonical),
        "@@ROBOTS@@": robots,
        "@@OG_TYPE@@": og_type,
        "@@OG_IMAGE@@": esc(og_image),
        "@@OG_ALT@@": esc(og_alt),
        "@@OG_ANCHO@@": str(ANCHO_OG),
        "@@OG_ALTO@@": str(ALTO_OG),
        "@@AUTOR@@": esc(AUTOR),
        "@@EXTRA_HEAD@@": extra,
        "@@CONTENIDO@@": contenido,
    }
    for clave, valor in cambios.items():
        if clave == "@@CONTENIDO@@":
            continue
        pagina = pagina.replace(clave, valor)
    pagina = pagina.replace("@@CONTENIDO@@", contenido, 1)
    if "@@" in pagina:
        raise Fallo("Quedó un hueco sin rellenar en la plantilla de la página.")
    pagina = pagina.replace("{{", "&#123;&#123;").replace("{%", "&#123;%")
    if "Imagen pendiente" in pagina or 'class="ph"' in pagina:
        raise Fallo("La página salió con un hueco de imagen. No se publica.")
    return poner_version(pagina)


def ld_blog():
    return '<script type="application/ld+json">' + json_seguro({
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Artículos de avicultura | Granja Rentable",
        "url": SITIO + "/blog/",
        "inLanguage": "es-419",
        "author": {"@type": "Person", "name": AUTOR},
        "publisher": {"@type": "Organization", "name": EDITOR, "logo": LOGO},
    }) + "</script>"


def ld_articulo(post, canonical):
    articulo = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": post["titulo"],
        "description": post["descripcion"],
        "image": SITIO + "/" + post["imagen_og"],
        "datePublished": post["fecha"].isoformat(),
        "dateModified": post["actualizado"].isoformat(),
        "inLanguage": "es-419",
        "author": {"@type": "Person", "name": post.get("autor") or AUTOR},
        "publisher": {
            "@type": "Organization",
            "name": EDITOR,
            "logo": {"@type": "ImageObject", "url": LOGO},
        },
        "mainEntityOfPage": canonical,
        "articleSection": CATS[post["categoria"]]["nombre"],
    }
    migas = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Artículos", "item": SITIO + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": CATS[post["categoria"]]["nombre"],
             "item": SITIO + "/blog/" + CATS[post["categoria"]]["slug"] + ".html"},
            {"@type": "ListItem", "position": 4, "name": post["titulo"], "item": canonical},
        ],
    }
    return ('<script type="application/ld+json">' + json_seguro(articulo) + "</script>\n"
            + '<script type="application/ld+json">' + json_seguro(migas) + "</script>")


def ld_faq(preguntas):
    if not preguntas:
        return ""
    return '<script type="application/ld+json">' + json_seguro({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": pregunta,
            "acceptedAnswer": {"@type": "Answer", "text": respuesta},
        } for pregunta, respuesta in preguntas],
    }) + "</script>\n"


def ld_categoria(meta):
    migas = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Artículos", "item": SITIO + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": meta["nombre"],
             "item": SITIO + "/blog/" + meta["slug"] + ".html"},
        ],
    }
    return '<script type="application/ld+json">' + json_seguro(migas) + "</script>"


def paginas_html(raiz):
    for ruta in raiz.rglob("*.html"):
        rel = ruta.relative_to(raiz).as_posix()
        if rel.startswith(("_", "blog/plantillas/", "blog/pruebas/", "blog/posts/", f"{CARPETA_POSTS}/")):
            continue
        if "/_" in rel:
            continue
        if retirada("/" + rel):
            continue
        if rel.startswith("blog/") and rel not in GUIAS_HTML_SITEMAP:
            continue
        if rel.startswith("noticias/"):
            continue
        yield rel, ruta


GUIAS_HTML_SITEMAP = (
    "blog/comprar-huevos-fertiles-envio.html",
    "blog/cuantos-nidales-para-gallinas.html",
    "normativa-avicola/index.html",
)


class MetadatosSitemap(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        datos = {k: v or "" for k, v in attrs}
        if tag == "link" and "canonical" in datos.get("rel", "").lower().split():
            self.canonicals.append(datos.get("href", ""))
        elif tag == "meta" and datos.get("name", "").lower() in {"robots", "googlebot"}:
            self.noindex |= bool(set(re.split(r"[\s,]+", datos.get("content", "").lower())) & {"noindex", "none"})


def entradas_guias_html(raiz, generadas):
    # Solo guías editoriales que viven directamente en HTML. No sumar duplicados,
    # páginas redirigidas ni documentos que excluyan a los buscadores.
    for rel in GUIAS_HTML_SITEMAP:
        ruta = raiz / rel
        # Fuera de blog/ las páginas reciben menú y pie, pero no una
        # entrada de artículo. También deben pasar el filtro de metadatos.
        if (rel.startswith("blog/") and rel in generadas) or not ruta.is_file():
            continue
        url = SITIO + "/" + rel
        meta = MetadatosSitemap()
        meta.feed(ruta.read_text(encoding="utf-8"))
        meta.close()
        if meta.canonicals == [url] and not meta.noindex:
            yield url, None


def actualizar_sitemap(texto, entradas):
    # Conservar la primera fecha cuando coinciden dos fuentes.
    unicas = {}
    for loc, lastmod in entradas:
        unicas.setdefault(loc, lastmod)
    # Limpiar también las bajas: una guía autónoma puede perder su
    # canonical, pasar a noindex o desaparecer entre dos generaciones.
    for rel in GUIAS_HTML_SITEMAP:
        if not rel.startswith("blog/"):
            loc = re.escape(SITIO + "/" + rel)
            texto = re.sub(r"\s*<url>\s*<loc>" + loc + r"</loc>.*?</url>", "", texto, flags=re.S)
    texto = re.sub(r"\s*<url>\s*<loc>https://granjarentable.com/blog[^<]*</loc>.*?</url>", "", texto, flags=re.S)
    texto = re.sub(r"\s*<url>\s*<loc>https://granjarentable.com/noticias[^<]*</loc>.*?</url>", "", texto, flags=re.S)
    # La tienda se conserva en el repositorio, no en el sitemap ni en Pages.
    texto = re.sub(r"\s*<url>\s*<loc>https://granjarentable\.com/(?:tienda(?:/[^<]*)?|comparativas/[^<]*|recomendados\.html)</loc>.*?</url>", "", texto, flags=re.S)
    # También se retiran las fichas viejas de producto físico en /producto/.
    texto = re.sub(
        r"\s*<url>\s*<loc>https://granjarentable.com/producto/[^<]*</loc>.*?</url>",
        "", texto, flags=re.S)
    bloque = []
    for loc, lastmod in unicas.items():
        if lastmod:
            bloque.append(f"<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")
        else:
            bloque.append(f"<url><loc>{loc}</loc></url>")
    if "</urlset>" not in texto:
        raise Fallo("sitemap.xml no tiene </urlset>.")
    extra = ("\n" + "\n".join(bloque) + "\n") if bloque else "\n"
    return texto.replace("</urlset>", extra + "</urlset>")


# Estas dos guías se conservan en su HTML original. No son Markdown nuevos
# ni modifican la paginación, las fechas de los artículos o el sitemap.
GUIAS_HEREDADAS = {
    "blog/comprar-huevos-fertiles-envio.html": ("incubacion", ["general"], ["incubacion"]),
    "blog/cuantos-nidales-para-gallinas.html": ("ponedoras", ["gallinas"], ["instalaciones"]),
}


class DatosLectura(MetadatosSitemap):
    """Extrae solo texto editorial visible y verifica los metadatos de la página."""
    def __init__(self):
        super().__init__()
        self.en_titulo = False
        self.titulo = ""
        self.descripcion = ""
        self.redirige = False

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        if tag == "h1":
            self.en_titulo = True
        if tag == "meta":
            a = {k: v or "" for k, v in attrs}
            if a.get("name", "").lower() == "description":
                self.descripcion = a.get("content", "")
            if a.get("http-equiv", "").lower() == "refresh":
                self.redirige = True

    def handle_data(self, datos):
        if self.en_titulo:
            self.titulo += datos

    def handle_endtag(self, tag):
        if tag == "h1":
            self.en_titulo = False


# Solo hay filtro para recursos que realmente se construyen y admiten indexación.
# El orden del programa de lectura es independiente de la fecha de cada artículo.
AVES_LOTE = ["pollos", "gallinas", "codornices"]
NAVES = ["mediana", "grande-profesional"]
PROFESIONALES = {
    # Ruta local: sección, aves tratadas, temas y escenarios editoriales de escala.
    "material-profesional/alimentacion-automatica.html": ("Material y equipos", AVES_LOTE, ["material", "alimentacion"], NAVES),
    "datos-del-lote/index.html": ("Datos del lote", AVES_LOTE, ["calculadoras", "manejo"], ["todos"]),
    "zona-academica-avicola/index.html": ("Zona académica", AVES_LOTE, ["calculadoras", "salud"], ["todos"]),
}


def ruta_profesional(recursos, categoria=""):
    """Enlaces en HTML por orden editorial, exclusivamente a recursos públicos."""
    aves = {"engorde": "pollos", "ponedoras": "gallinas", "codornices": "codornices"}
    if categoria and categoria not in aves:
        return ""
    por_ruta = {f["href"]: f for f in recursos}
    enlaces = []
    for rel, (_, especies, _, _) in PROFESIONALES.items():
        if categoria and aves[categoria] not in especies:
            continue
        ruta = "/" + rel
        ficha = por_ruta.get(ruta)
        if ficha is None and ruta.endswith("/index.html"):
            ficha = por_ruta.get(ruta[:-10])
        if ficha:
            enlaces.append(f'<li><a href="{esc(ficha["href"])}">{esc(ficha["titulo"])}</a></li>')
    if not enlaces:
        return ""
    return ('<nav class="panel blog-rutas" aria-labelledby="rutas-profesionales">'
            '<h2 id="rutas-profesionales">Equipos y datos del lote</h2><ul>'
            + "".join(enlaces) + "</ul></nav>")


def sitemap_profesional(texto, recursos):
    """Solo administrar las direcciones exactas del registro y sus dos formas de índice."""
    urls = {"/" + ruta for ruta in PROFESIONALES}
    urls.update({ruta[:-10] for ruta in urls if ruta.endswith("/index.html")})
    for ruta in sorted(urls):
        loc = re.escape(SITIO + ruta)
        texto = re.sub(r"\s*<url>\s*<loc>" + loc + r"</loc>.*?</url>", "", texto, flags=re.S)
    return texto, [(SITIO + f["href"], None) for f in recursos if f["href"] in urls]


def tipo_lectura(rel):
    if rel in PROFESIONALES:
        return PROFESIONALES[rel][:3]
    if rel in GUIAS_HEREDADAS:
        clave, especies, temas = GUIAS_HEREDADAS[rel]
        return CATS[clave]["nombre"], especies, temas
    if rel in ("calculadora.html", "calculadoras.html", "hoja-registro-puesta.html"):
        return "Calculadoras y registros", [], ["calculadoras"]
    if rel.startswith("app-codornices/"):
        return "Calculadoras y registros", ["codornices"], ["calculadoras"]
    if rel.startswith("pollos/") or rel == "pollos-engorde.html":
        return "Líneas de pollos", ["pollos"], ["razas-huevos"]
    if rel.startswith("razas/") or rel == "razas.html":
        return "Razas", [], ["razas-huevos"]
    if rel.startswith("enfermedades/") or rel == "enfermedades.html":
        return "Enfermedades", [], ["salud"]
    if rel.startswith("normativa-avicola/"):
        return "Normativa", [], ["normativa"]
    if rel.startswith(("material-profesional/", "comparativas/")):
        return "Material y equipos", [], ["material"]
    if rel.startswith(("guia-", "guias/", "veterinaria-avicola/")) or rel == "guias.html":
        return "Guías", [], []


def recursos_busqueda(raiz, archivos):
    """Solo rutas editoriales locales, públicas y autocanónicas. Sin red ni rastreo."""
    recursos = []
    estaticas = {}
    for rel in GUIAS_HEREDADAS:
        if (raiz / rel).is_file():
            estaticas[rel] = (raiz / rel).read_text(encoding="utf-8")
    for rel, pagina in sorted({**archivos, **estaticas}.items()):
        tipo = tipo_lectura(rel)
        if not tipo or not rel.endswith(".html"):
            continue
        datos = DatosLectura()
        datos.feed(pagina)
        datos.close()
        if datos.noindex or datos.redirige or len(datos.canonicals) != 1:
            continue
        url = datos.canonicals[0]
        propio = SITIO + "/" + rel
        if url != propio and not (rel.endswith("/index.html") and url == propio[:-10]):
            continue
        titulo = " ".join(datos.titulo.split())
        if not titulo:
            continue
        grupo, especies, temas = tipo
        recursos.append({
            "titulo": titulo, "descripcion": datos.descripcion, "categoria": grupo,
            "especies": [ESPECIES[e] for e in especies], "temas": [TEMAS[t] for t in temas],
            "nivel": [NIVELES[n] for n in PROFESIONALES[rel][3]] if rel in PROFESIONALES else "",
            "href": url[len(SITIO):],
        })
    return recursos


def filtro_blog(clave, etiqueta, opciones):
    if not opciones:
        return ""
    return (f'<label>{esc(etiqueta)}<select data-blog-filtro="{clave}" aria-controls="resultados-articulos">'
            '<option value="">Sin filtro</option>'
            + "".join(f'<option value="{esc(op)}">{esc(op)}</option>' for op in opciones)
            + '</select></label>')


def buscador_blog(posts, recursos=()):
    """Un único índice local. Los selectores se forman con lo que sí está publicado."""
    indice = [
        {"titulo": p["titulo"], "descripcion": p["descripcion"],
         "categoria": CATS[p["categoria"]]["nombre"],
         "especies": [ESPECIES[e] for e in p.get("especies", [])],
         "temas": [TEMAS[t] for t in p.get("temas", [])],
         "nivel": NIVELES.get(p.get("nivel"), ""),
         "href": url_post(p["slug"])}
        for p in posts if p.get("publicar") and not p.get("noindex")
    ]
    if not indice:
        return ""
    vistos = {f["href"] for f in indice}
    for recurso in recursos:
        if recurso["href"] not in vistos:
            indice.append(recurso)
            vistos.add(recurso["href"])
    filtros = filtro_blog("categoria", "Sección", sorted({f["categoria"] for f in indice}))
    for clave, etiqueta, tabla in (("especies", "Ave", ESPECIES), ("temas", "Tema", TEMAS), ("nivel", "Nivel", NIVELES)):
        presentes = {x for f in indice for x in (f[clave] if isinstance(f[clave], list) else [f[clave]])}
        filtros += filtro_blog(clave, etiqueta, [v for v in tabla.values() if v in presentes])
    return ('''<form class="panel blog-buscador" role="search" aria-label="Buscar en Granja Rentable" data-blog-buscar hidden>
<label for="buscar-articulo">Buscar artículos y recursos</label>
<p id="buscar-articulo-ayuda">Busca entre artículos, guías y herramientas. Combina los filtros para encontrar una lectura por ave, tema y nivel.</p>
<div class="blog-buscador-campos"><input id="buscar-articulo" type="search" maxlength="120" autocomplete="off" aria-describedby="buscar-articulo-ayuda" aria-controls="resultados-articulos"><button class="btn sec" type="button" data-blog-limpiar>Limpiar filtros y búsqueda</button></div>
<div class="blog-filtros">''' + filtros + '''
<label>Orden<select data-blog-orden aria-controls="resultados-articulos">
<option value="">Relevancia</option><option value="titulo">Título A–Z</option><option value="nivel">Por nivel</option>
</select></label></div>
<p role="status" aria-live="polite" aria-atomic="true" data-blog-estado></p>
</form>
<div id="resultados-articulos" data-blog-resultados hidden></div>
'''
            + '<script type="application/json" data-blog-indice>'
            + json_seguro(indice) + '</script>\n'
            + '<script defer src="../js/blog-buscar.js"></script>\n')


def secciones_nivel(grupo):
    """Orden de lectura estable. Dentro de cada nivel, primero los más recientes."""
    partes, enlaces = [], []
    for nivel, nombre in [*NIVELES.items(), ("", "Otras lecturas")]:
        bloque = [p for p in grupo if p.get("nivel", "") == nivel]
        if not bloque:
            continue
        ident = "lecturas-" + (nivel or "otras")
        enlaces.append(f'<a href="#{ident}">{esc(nombre)} ({len(bloque)})</a>')
        partes.append(f'<section class="blog-nivel" aria-labelledby="{ident}"><h2 id="{ident}">{esc(nombre)}</h2>\n'
                      '<div class="pgrid">\n' + "\n".join(tarjeta(p, "../", sizes=SIZES_CATEGORIA, en_categoria=True) for p in bloque) + "\n</div></section>")
    if len(enlaces) > 1:
        partes.insert(0, '<nav class="blog-atajos" aria-label="Ir a un nivel">' + "\n".join(enlaces) + "</nav>")
    return "\n".join(partes)


def planificar(raiz, incluir_borradores=False):
    raiz = Path(raiz)
    if (raiz / ".nojekyll").exists():
        return ["Hay un .nojekyll en la raíz. Quítalo: si sigue ahí, Pages puede copiar las fuentes. La web sale solo de la Action, con _site/."], {}, []
    errores = []
    posts, errores_posts = cargar_posts(raiz, incluir_borradores)
    errores.extend(errores_posts)
    if errores:
        return errores, {}, []
    publicados = [p for p in posts if p["publicar"] or incluir_borradores]
    publicados.sort(key=lambda p: (p["fecha"], p["slug"]), reverse=True)
    # Las fichas noindex siguen publicadas, pero no salen en el índice, las páginas ni las categorías.
    visibles = [p for p in publicados if not p.get("noindex")]
    por_slug = {p["slug"]: p for p in publicados}
    for post in publicados:
        for slug in post.get("relacionados") or []:
            if slug == post["slug"] or slug not in por_slug:
                errores.append(f"{post['origen']}: relacionados apunta a {slug}, que no está publicado.")
    if errores:
        return errores, {}, []
    noticias, errores_noticias = cargar_noticias(raiz, incluir_borradores)
    if errores_noticias:
        return errores_noticias, {}, []
    activo = anuncios_activos(raiz)
    try:
        menu_html = (raiz / "blog" / "plantillas" / "menu.html").read_text(encoding="utf-8")
        pie_html = (raiz / "blog" / "plantillas" / "pie-sitio.html").read_text(encoding="utf-8")
        shell = (raiz / "blog" / "plantillas" / "pagina.html").read_text(encoding="utf-8")
    except OSError as exc:
        return [f"No pude leer las plantillas del blog: {exc}"], {}, []
    if "/blog/" not in menu_html or "Artículos" not in menu_html:
        return ["La plantilla del menú no incluye Artículos."], {}, []
    hay_posts = bool(publicados)
    menu_html = menu_segun_posts(menu_html, hay_posts)
    pie_html = pie_segun_posts(pie_html, hay_posts)
    archivos = {}
    try:
        for rel, ruta in paginas_html(raiz):
            nuevo, _ = aplicar_menu(ruta.read_text(encoding="utf-8"), rel, menu_html, pie_html, hay_posts)
            nuevo = limpiar_tienda(rel, nuevo)
            if rel == "index.html":
                nuevo = actualizar_portada(nuevo, visibles)
                nuevo = actualizar_portada_noticias(nuevo, noticias)
            elif rel == "guias.html":
                # El contador estático y el filtro de guias.js parten de las mismas tarjetas.
                cantidad = len(re.findall(r'<a\b[^>]*\sdata-guide(?=[\s=>])', nuevo))
                nuevo = re.sub(r'(<p id="resultado-guias"[^>]*>)[^<]*(</p>)',
                               lambda m: m[1] + f"{cantidad} guías disponibles" + m[2], nuevo, count=1)
            archivos[rel] = nuevo
    except Fallo as exc:
        return [str(exc)], {}, []
    catalogo = cargar_catalogo(raiz)
    recursos = recursos_busqueda(raiz, archivos)
    busqueda = buscador_blog(visibles, recursos)
    titulo_blog = "Artículos de avicultura para tu granja | Granja Rentable"
    descripcion_blog = "Artículos de avicultura por especie, tema y nivel. Encuentra guías, calculadoras y lecturas para pollos de engorde, gallinas y codornices."
    og_portada = OG_PREDETERMINADA
    cortes = repartir_posts(len(visibles), POR_PAGINA) if visibles else [(0, 0)]
    paginas_indice = len(cortes)
    for numero in range(1, paginas_indice + 1):
        rel = "blog/index.html" if numero == 1 else f"blog/pagina-{numero}.html"
        canonical = SITIO + "/blog/" if numero == 1 else SITIO + f"/blog/pagina-{numero}.html"
        if numero == 1:
            titulo_pagina = titulo_blog
            descripcion_pagina = descripcion_blog
            h1 = "Artículos de avicultura"
            lead = "Elige una categoría para leer por nivel o recorre las publicaciones desde la más reciente."
        else:
            titulo_pagina = f"Artículos de avicultura, página {numero} | Granja Rentable"
            descripcion_pagina = (f"Página {numero} de los artículos de avicultura de Granja Rentable: "
                                  "gallinas, pollos, incubación, salud, alimentación, negocios y codornices.")
            h1 = f"Artículos de avicultura, página {numero}"
            lead = "Las publicaciones siguen el orden de fecha. En cada categoría puedes elegir el nivel de lectura."
        hero = ('<section class="page-hero">\n<p class="kicker">Artículos</p>\n'
                f"<h1>{esc(h1)}</h1>\n<p>{esc(lead)}</p>\n</section>")
        contenido = "\n".join(parte for parte in [
            hero,
            anuncio("banner", activo),
            categorias_nav("", visibles),
            busqueda,
            '<div data-blog-listado>\n' + listado(visibles, numero, cortes) + (ruta_profesional(recursos) if numero == 1 else "") + "\n</div>",
            bloque_guias("../"),
            '<div data-publicidad-discreta></div>' if numero == 1 else '',
            bloque_curso("../"),
            anuncio("rect", activo),
        ] if parte)
        archivos[rel] = envolver(
            shell, rel, titulo_pagina, descripcion_pagina, canonical,
            "index,follow" if visibles else "noindex,follow", "website",
            og_portada, OG_PREDETERMINADA_ALT, ld_blog() + '<link rel="stylesheet" href="../css/blog-buscar.css"><link rel="stylesheet" href="../css/banners-ventas.css?v=20261127-amazon-shop">', contenido, menu_html, pie_html)
    for clave, meta in ((c[0], CATS[c[0]]) for c in CATEGORIAS):
        grupo = [p for p in visibles if p["categoria"] == clave]
        indexable = len(grupo) >= MINIMO_CATEGORIA and clave not in CATEGORIAS_NOINDEX
        con_anuncios = activo and clave not in CATEGORIAS_NOINDEX
        rel = f"blog/{meta['slug']}.html"
        # Conservar las ocho direcciones históricas incluso en un despliegue limpio.
        # Una categoría sin lecturas remite al blog, sin índice vacío ni enlaces desde el menú.
        if not grupo:
            archivos[rel] = (
                '<!doctype html><html lang="es"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                '<meta name="robots" content="noindex,follow">'
                '<meta http-equiv="refresh" content="0;url=/blog/">'
                f'<link rel="canonical" href="{SITIO}/blog/">'
                '<title>Artículos de avicultura | Granja Rentable</title></head>'
                '<body><a href="/blog/">Ver todos los artículos de avicultura</a></body></html>\n')
            continue
        canonical = SITIO + "/blog/" + meta["slug"] + ".html"
        titulo = f"{meta['nombre']} | Artículos | Granja Rentable"
        descripcion = f"Lecturas de {meta['nombre'].lower()} agrupadas por nivel. Dentro de cada grupo aparecen primero las más recientes."
        hero = (f'<section class="page-hero">\n<nav class="crumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> › <a href="/blog/">Artículos</a> › '
                f'<span aria-current="page">{esc(meta["nombre"])}</span></nav>\n'
                f'<p class="kicker">Artículos</p>\n<h1>{esc(meta["nombre"])}</h1>\n'
                f'<p>{esc(descripcion)}</p>\n</section>')
        rejilla = secciones_nivel(grupo) + ruta_profesional(recursos, clave)
        for lectura in recursos:
            if lectura["categoria"] == meta["nombre"]:
                rejilla += (f'<p class="panel">Guía complementaria · <a href="{esc(lectura["href"])}">'
                            f'{esc(lectura["titulo"])}</a></p>')
        contenido = "\n".join(parte for parte in [
            hero, anuncio("banner", con_anuncios), categorias_nav(clave, visibles),
            busqueda, '<div data-blog-listado>\n' + rejilla + "\n</div>",
            bloque_guias("../"), bloque_curso("../"), anuncio("rect", con_anuncios),
        ] if parte)
        archivos[rel] = envolver(
            shell, rel, titulo, DESCRIPCIONES_CATEGORIA.get(clave, descripcion), canonical,
            "index,follow" if indexable else "noindex,follow",
            "website", og_portada, OG_PREDETERMINADA_ALT, ld_categoria(meta) + '<link rel="stylesheet" href="../css/blog-buscar.css"><link rel="stylesheet" href="../css/banners-ventas.css?v=20261127-amazon-shop">',
            contenido, menu_html, pie_html)
    for post in publicados:
        rel = f"blog/{post['slug']}.html"
        canonical = SITIO + "/blog/" + post["slug"] + ".html"
        titulo = titulo_visible(post["titulo_seo"])
        extra = ld_articulo(post, canonical) + "\n" + ld_faq(post.get("faq") or [])
        robots = "noindex,follow" if post.get("noindex") else "index,follow"
        archivos[rel] = envolver(
            shell, rel, titulo, post["descripcion"], canonical, robots, "article",
            SITIO + "/" + post["imagen_og"], post["imagen_alt"], extra,
            html_post(post, publicados, catalogo, raiz, activo), menu_html, pie_html)
    for noticia in noticias:
        if not noticia["publicar"] and not incluir_borradores:
            continue
        rel = f"noticias/{noticia['slug']}.html"
        canonical = SITIO + "/noticias/" + noticia["slug"] + ".html"
        archivos[rel] = envolver(
            shell, rel, titulo_visible(noticia["titulo_seo"]), noticia["descripcion"],
            canonical, "index,follow", "article",
            SITIO + "/" + noticia["imagen_og"], noticia["imagen_alt"],
            ld_noticia(noticia, canonical), html_noticia(noticia), menu_html, pie_html)
    archivos["noticias/index.html"] = envolver(
        shell, "noticias/index.html", "Noticias de avicultura | Granja Rentable",
        DESCRIPCION_NOTICIAS, SITIO + "/noticias/", "index,follow", "website",
        OG_PREDETERMINADA, OG_PREDETERMINADA_ALT, ld_noticias(),
        pagina_noticias(noticias, incluir_borradores), menu_html, pie_html)
    entradas = []
    if publicados:
        fuente_fecha = visibles or publicados
        entradas.append((SITIO + "/blog/", max(p["actualizado"] for p in fuente_fecha).isoformat()))
    for numero in range(2, paginas_indice + 1):
        inicio, fin = cortes[numero - 1]
        corte = visibles[inicio:fin]
        last = max((p["actualizado"] for p in corte), default=None)
        entradas.append((SITIO + f"/blog/pagina-{numero}.html", last.isoformat() if last else None))
    for clave in (c[0] for c in CATEGORIAS):
        grupo = [p for p in visibles if p["categoria"] == clave]
        if len(grupo) >= MINIMO_CATEGORIA and clave not in CATEGORIAS_NOINDEX:
            entradas.append((SITIO + "/blog/" + CATS[clave]["slug"] + ".html",
                             max(p["actualizado"] for p in grupo).isoformat()))
    for post in publicados:
        if post.get("noindex"):
            continue
        entradas.append((SITIO + "/blog/" + post["slug"] + ".html", post["actualizado"].isoformat()))
    publicadas_noticias = [n for n in noticias if n["publicar"]]
    if publicadas_noticias:
        entradas.append((SITIO + "/noticias/", max(n["actualizado"] for n in publicadas_noticias).isoformat()))
        for n in publicadas_noticias:
            entradas.append((SITIO + "/noticias/" + n["slug"] + ".html", n["actualizado"].isoformat()))
    else:
        entradas.append((SITIO + "/noticias/", None))
    entradas.extend(entradas_guias_html(raiz, {f"blog/{p['slug']}.html" for p in publicados}))
    sitemap = raiz / "sitemap.xml"
    if sitemap.is_file():
        texto, profesionales = sitemap_profesional(sitemap.read_text(encoding="utf-8"), recursos)
        archivos["sitemap.xml"] = actualizar_sitemap(texto, entradas + profesionales)
    else:
        errores.append("No está sitemap.xml.")
    borrar = []
    blog = raiz / "blog"
    if blog.is_dir():
        for ruta in blog.glob("*.html"):
            rel = f"blog/{ruta.name}"
            if rel not in archivos:
                texto = ruta.read_text(encoding="utf-8", errors="replace")
                if MARCA_PAGINA in texto:
                    borrar.append(rel)
    carpeta_noticias = raiz / "noticias"
    if carpeta_noticias.is_dir():
        for ruta in carpeta_noticias.glob("*.html"):
            rel = f"noticias/{ruta.name}"
            if rel not in archivos:
                texto = ruta.read_text(encoding="utf-8", errors="replace")
                if MARCA_PAGINA in texto:
                    borrar.append(rel)
    for rel in list(archivos):
        if rel.startswith(("blog/posts/", "blog/plantillas/", "blog/pruebas/", f"{CARPETA_POSTS}/", "_")) or "/_" in rel:
            errores.append(f"El generador iba a escribir en una carpeta excluida: {rel}")
    if errores:
        return errores, {}, []
    por_rel = {f"blog/{p['slug']}.html": p for p in publicados}
    for rel, html in list(archivos.items()):
        if not rel.endswith(".html"):
            continue
        html = ajustar_cta_raza(rel, html)
        html = colocar_banners(rel, html, raiz, por_rel.get(rel))
        archivos[rel] = aplicar_pwa(rel, limpiar_tienda(rel, html))
    return errores, archivos, borrar


def escribir(raiz, archivos, borrar):
    raiz = Path(raiz)
    for rel, texto in archivos.items():
        destino = raiz / rel
        if destino.is_file() and destino.read_text(encoding="utf-8") == texto:
            continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf-8")
    for rel in borrar:
        ruta = raiz / rel
        if ruta.is_file():
            ruta.unlink()


def generar(raiz, incluir_borradores=False):
    errores, archivos, borrar = planificar(raiz, incluir_borradores=incluir_borradores)
    if errores:
        return errores
    escribir(raiz, archivos, borrar)
    escribir_iconos(raiz)
    return []


def main(argv):
    if os.environ.get("GITHUB_ACTIONS") and "--incluir-borradores" in argv:
        print("La Action no publica borradores.", file=sys.stderr)
        return 1
    incluir = "--incluir-borradores" in argv
    raiz = Path(__file__).resolve().parents[1]
    # Los PDF de descargas/ viajan como texto ASCII85 (el binario se corrompe
    # al subirlo con herramientas de texto): se restaura el binario exacto
    # antes de generar, para que la publicación sirva la versión buena.
    try:
        import decodificar_pdf

        decodificar_pdf.main()
    except Exception as exc:  # un fallo aquí no debe tumbar la publicación
        print(f"Aviso: no se restauraron los PDF ({exc}).", file=sys.stderr)
    # Los iconos binarios (favicon) viajan igual, como texto ASCII85.
    try:
        import decodificar_iconos

        decodificar_iconos.main()
    except Exception as exc:  # un fallo aquí no debe tumbar la publicación
        print(f"Aviso: no se restauraron los iconos ({exc}).", file=sys.stderr)
    errores = generar(raiz, incluir_borradores=incluir)
    if errores:
        for error in errores:
            print(error, file=sys.stderr)
        print("No se escribió nada.", file=sys.stderr)
        return 1
    print("Listo. Los borradores no salen en la web ni en el sitemap.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
