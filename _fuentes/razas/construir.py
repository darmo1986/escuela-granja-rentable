#!/usr/bin/env python3
"""Construye las fichas de raza: razas/<slug>.html, el bloque de razas.html y el sitemap.

Fuentes: _fuentes/razas/fichas/<slug>.md (texto aprobado) y _fuentes/razas/medios.json
(foto, vídeo, alt y crédito). Medios en img/razas/<slug>.webp (o el archivo indicado en el campo "foto" de medios.json), <slug>.mp4 y <slug>-poster.webp.
Uso: python3 _fuentes/razas/construir.py
     python3 _fuentes/razas/construir.py --solo-catalogo

El menú sale de blog/plantillas/menu.html (rutas de raíz, bloque menu:inicio).
--solo-catalogo actualiza razas.html y la ficha rápida que falte, sin reescribir el resto de cada ficha.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTE = Path(__file__).resolve().parent
SITIO = "https://granjarentable.com"
PLANTILLA = RAIZ / "enfermedades" / "coriza.html"
PROHIBIDO = re.compile(r"\b(dosis|mg/kg|ml/l|antibi[oó]tico|inyect)", re.I)
FECHA_DEFECTO = "2026-11-10"  # fecha de publicación de las 20 fichas originales
FECHA_HUB = "2026-12-06"  # catálogo y comparador
ALT_EBOOK = "Guías de Granja Rentable: pienso propio, ponedoras y cómo empezar, a 3 USD cada una"
ALT_YOUTUBE = "Mira el vídeo de esta raza en el canal de YouTube de Granja Rentable"
ALT_PREMIUM = "Asesoramiento Premium de Granja Rentable: 29 euros, 10 consultas por escrito en un mes"
ALT_RAZA = "Elige tu raza: compara las fichas de gallinas de Granja Rentable"


# Títulos que «Cómo es la {nombre}» deja raros: falta el sustantivo, el nombre es plural
# o masculino, o «Galiña» ya significa gallina.
TITULOS_COMO = {
    "cuello-desnudo": "Cómo es la gallina Cuello desnudo",
    "galina-de-mos": "Cómo es la gallina de Mos",
    "faverolles": "Cómo es la gallina Faverolles",
    "hamburgo": "Cómo es la gallina de Hamburgo",
    "new-hampshire": "Cómo es la gallina New Hampshire",
    "islandesa": "Cómo es la gallina islandesa",
    "bresse": "Cómo es la gallina de Bresse",
    "gallina-surena": "Cómo es la gallina Sureña",
    "bielefelder": "Cómo es la gallina Bielefelder",
    "serama": "Cómo es la gallina Serama",
    "indio-gigante": "Cómo es la gallina Índio Gigante",
    "combatiente-espanol": "Cómo es la gallina Combatiente español",
    "sebright": "Cómo es la gallina Sebright",
}


def titulo_como_es(slug, nombre):
    return TITULOS_COMO.get(slug, f"Cómo es la {nombre}")


def archivo_foto(medio, slug):
    """Archivo real de la foto. Si «foto» ya acaba en .webp, no se añade otra vez."""
    nombre = medio.get("foto") or f"{slug}.webp"
    if not nombre.lower().endswith(".webp"):
        nombre += ".webp"
    return nombre


def foto_nombre(medio, slug):
    return archivo_foto(medio, slug)


def banner_foto(archivo, alt, href):
    return (f'<p class="gr-banner-foto"><a href="{esc(href)}"><img src="../img/banners/razas/{archivo}" '
            f'alt="{esc(alt)}" width="1200" height="300" loading="lazy" decoding="async"></a></p>')


def destino_guia(etiquetas):
    """Mismo reparto arriba y abajo: ponedoras, carne o doble propósito, y el resto."""
    tags = set(etiquetas)
    if "puesta" in tags and "carne" not in tags and "doble" not in tags:
        return "alimenta-ponedoras", "Alimenta bien a tus ponedoras", "Para la puesta, la guía es"
    if "carne" in tags or "doble" in tags:
        return "guia-empezar", "Guía para empezar tu granja", "Para carne o doble propósito, la guía es"
    return "guia-empezar", "Guía para empezar tu granja", "Para esta raza, la guía es"


def enlace_guia(etiquetas, contenido):
    ancla, nombre, _ = destino_guia(etiquetas)
    href = ("../ebooks/?utm_source=web&utm_medium=ficha&utm_campaign=razas"
            f"&utm_content={contenido}#{ancla}")
    return f'<a href="{esc(href)}">{esc(nombre)}</a>'


def cta_guia(etiquetas):
    _, _, frase = destino_guia(etiquetas)
    ancla, _, _ = destino_guia(etiquetas)
    enlace = enlace_guia(etiquetas, "arriba")
    banner = ("../ebooks/?utm_source=web&utm_medium=ficha&utm_campaign=razas"
              f"&utm_content=arriba#{ancla}")
    return (f'<p class="gr-cta-guia">{frase} {enlace}, '
            f'a 3,00 USD en la página de ebooks.</p>\n'
            + banner_foto("banner-ebooks-1200x300.webp", ALT_EBOOK, banner))


def esc(t):
    return html.escape(t, quote=True)


def frontmatter(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not m:
        raise SystemExit("Falta frontmatter")
    datos = {}
    for linea in m.group(1).splitlines():
        k, _, v = linea.partition(":")
        datos[k.strip()] = v.strip().strip('"')
    return datos, texto[m.end():]


def en_linea(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    def enlace(texto, url):
        rel = "" if url.startswith(SITIO + "/") else ' rel="nofollow noopener"'
        return f'<a href="{url}"{rel}>{texto}</a>'
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
               lambda m: enlace(m.group(1), m.group(2)), t)
    t = re.sub(r'(?<!href=")(https?://[^\s<)"]+)',
               lambda m: enlace(m.group(1), m.group(1)), t)
    return t


def sin_notas_de_foto(cuerpo):
    """Quita las líneas que piden una foto que aún no está. No inventa otra imagen."""
    lineas = [ln for ln in cuerpo.splitlines() if not re.search(r"\bpendientes?\b", ln, re.I)]
    return "\n".join(lineas)


def md_a_html(cuerpo):
    out, lista, parrafo = [], None, []

    def cerrar():
        nonlocal lista
        if parrafo:
            out.append("<p>" + en_linea(" ".join(parrafo)) + "</p>")
            parrafo.clear()
        if lista:
            out.append(f"</{lista}>")
            lista = None

    for linea in cuerpo.splitlines():
        s = linea.strip()
        if not s:
            cerrar()
            continue
        if s.startswith("# "):
            cerrar()
            continue  # el H1 lo pone la plantilla
        if s.startswith("### "):
            cerrar(); out.append(f"<h3>{en_linea(s[4:])}</h3>"); continue
        if s.startswith("## "):
            cerrar(); out.append(f"<h2>{en_linea(s[3:])}</h2>"); continue
        if s.startswith("> "):
            cerrar(); out.append(f'<p class="fine">{en_linea(s[2:])}</p>'); continue
        m = re.match(r"^(\d+)\.\s+(.*)", s)
        if m or s.startswith("- "):
            if parrafo:
                out.append("<p>" + en_linea(" ".join(parrafo)) + "</p>"); parrafo.clear()
            tipo = "ol" if m else "ul"
            if lista != tipo:
                if lista:
                    out.append(f"</{lista}>")
                out.append(f"<{tipo}>"); lista = tipo
            out.append(f"<li>{en_linea(m.group(2) if m else s[2:])}</li>")
            continue
        if lista:
            out.append(f"</{lista}>"); lista = None
        parrafo.append(s)
    cerrar()
    # El catálogo y la ficha rápida leen el H2 del Markdown. En la página
    # basta el H3 de «Cómo es…» si ambos contienen el mismo párrafo simple.
    if out.count("<h2>Carácter</h2>") == out.count("<h3>Carácter</h3>") == 1:
        h2 = out.index("<h2>Carácter</h2>")
        h3 = out.index("<h3>Carácter</h3>")
        if (h2 + 2 < h3 and h3 + 2 < len(out)
                and out[h2 + 2].startswith("<h2>") and out[h3 + 2].startswith("<h3>")
                and re.fullmatch(r"<p>[^<]+</p>", out[h2 + 1])
                and out[h2 + 1] == out[h3 + 1]):
            del out[h2:h2 + 2]
    return "\n".join(out)


def galeria_html(medio):
    """Segunda foto o más, solo si medios.json trae una galería ya verificada."""
    fotos = medio.get("galeria") or []
    if not fotos:
        return ""
    from PIL import Image
    figs = []
    for foto in fotos:
        ruta = RAIZ / "img" / "razas" / foto["archivo"]
        with Image.open(ruta) as im:
            w, h = im.size
        figs.append(
            f'<figure>\n<img src="../img/razas/{foto["archivo"]}" width="{w}" height="{h}" '
            f'alt="{esc(foto["alt"])}" loading="lazy" decoding="async">\n'
            f'<figcaption>{credito_html(foto["credito"])}</figcaption>\n</figure>'
        )
    return (
        '\n<section class="raza-galeria" aria-label="Más fotos de la raza">\n'
        '<h2>Más fotos</h2>\n' + "\n".join(figs) + "\n</section>"
    )


def credito_html(c, que="Foto"):
    que = "Ilustración" if c.get("ilustracion") else que
    if c.get("envato"):
        return f"{que}: Envato Elements (licencia de uso)."
    lic = c["licencia"]
    if c.get("licencia_url"):
        lic = f'<a href="{c["licencia_url"]}" rel="license noopener">{esc(lic)}</a>'
    else:
        lic = esc(lic)
    nota = f", {esc(c['nota'])}" if c.get("nota") else ""
    if "flickr.com" in c["fuente"]:
        origen = "Flickr"
    elif "commons.wikimedia.org" in c["fuente"]:
        origen = "Wikimedia Commons"
    else:
        origen = c["fuente"].split("/")[2].removeprefix("www.")
    return f'{que}: {esc(c["autor"])}, {lic}, vía <a href="{c["fuente"]}" rel="noopener">{origen}</a>{nota}.'


def intro(cuerpo):
    for bloque in re.split(r"\n\s*\n", cuerpo):
        b = bloque.strip()
        if b and not b.startswith("#"):
            return " ".join(b.split())
    return ""


def sin_marcado(texto):
    """Quita énfasis de Markdown para no publicarlo en títulos o descriptions."""
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", texto)
    t = re.sub(r"__([^_]+)__", r"\1", t)
    t = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", t)
    t = re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"\1", t)
    return t


def meta_desc(texto, maximo=155):
    if len(texto) <= maximo:
        return texto
    corte = texto[:maximo]
    punto = corte.rfind(". ")
    if punto > 80:
        return corte[:punto + 1]
    return corte[:corte.rfind(" ")].rstrip(",;:") + "…"


def titulo_seo(texto):
    """Título único y de 60 caracteres como máximo, con la marca si cabe."""
    base = re.sub(r"\s*\|\s*Granja Rentable\s*$", "", texto).strip()
    sufijo = " | Granja Rentable"
    if len(base) + len(sufijo) <= 60:
        return base + sufijo
    if len(base) <= 60:
        return base
    return base[:59].rstrip(" ,;:|-") + "…"


NOTA_INTERNA = re.compile(
    r"\bno (?:hay|encontramos|pudimos|se pudo|damos)\b"
    r"|\blas (?:fuentes|fichas)\b[^.]{0,60}\bno (?:dan|describen|traen)\b"
    r"|web caída|dio error|sin (?:dato|cifra)",
    re.I,
)


def sin_notas_internas(texto):
    """Quita de la ficha rápida las frases que cuentan lo que no se encontró o no se pudo abrir.

    Si la primera frase de la sección es una de esas notas, la fila entera se omite:
    no se sustituye por otra frase que hable de otra cosa."""
    if NOTA_INTERNA.search(re.split(r"(?<=[.!?])\s+", " ".join(texto.split()), maxsplit=1)[0]):
        return ""
    lineas = []
    for linea in texto.splitlines():
        frases = [f for f in re.split(r"(?<=[.!?])\s+", linea) if not NOTA_INTERNA.search(f)]
        if frases:
            lineas.append(" ".join(frases))
    return "\n".join(lineas).strip()


def ficha_rapida_html(cuerpo):
    """Resumen compacto con lo que la ficha ya dice. Si la ficha no lo dice, la fila no se muestra."""
    def dato(nombres, n=150, completo=False):
        texto = sin_notas_internas(seccion(cuerpo, nombres))
        if not texto or re.match(r"\s*sin (?:dato|cifra)", texto, re.I):
            return ""
        if completo:
            todo = re.sub(r"\[\d+\]", "", texto)
            todo = " ".join(re.sub(r"^[-*]\s+", "", todo, flags=re.M).split())
            if todo and len(todo) <= n:
                return todo
        limpio = resumen(texto, n)
        return limpio if limpio and limpio != "—" else ""

    plano = re.sub(r"\[\d+\]", "", cuerpo)
    clo = ""
    m_clo = re.search(r"[^.\n]{0,90}cluec[^.\n]{0,90}\.", plano, re.I)
    if m_clo:
        # La frase entera: el recorte de 90 caracteres no puede empezar a mitad de palabra.
        inicio = max(plano.rfind(".", 0, m_clo.start()) + 1, plano.rfind("\n", 0, m_clo.start()) + 1)
        frase = " ".join(re.sub(r"^\s*[-*]\s+", "", plano[inicio:m_clo.end()]).split())
        if len(frase) <= 200 and not NOTA_INTERNA.search(frase):
            clo = frase
    quien = seccion(cuerpo, ["Para quién es"])
    if re.search(r"principiante|para empezar|buena opción para empezar", quien, re.I):
        principiantes = "La ficha la recomienda para empezar o para principiantes."
    else:
        principiantes = ""
    filas = [
        ("Aptitud", dato(["Aptitud", "Para qué sirve"])),
        ("Color del huevo", dato(["Color del huevo"])),
        ("Puesta", dato(["Puesta anual"], 170)),
        ("Peso", dato(["Peso"], 220, True)),
        ("Carácter", dato(["Temperamento", "Carácter"])),
        ("Clima", dato(["Clima"], 170)),
        ("Cloquez", clo),
        ("Principiantes", principiantes),
    ]
    filas = [(k, re.sub(r"\s+([,.;:])", r"\1", v)) for k, v in filas if v]
    # La cloquez no se repite si otra fila ya dice la misma frase.
    filas = [
        (k, v) for k, v in filas
        if not (k == "Cloquez" and any(v in otro for kk, otro in filas if kk != k))
    ]
    if not filas:
        return ""
    celdas = "\n".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in filas)
    return (
        '<section class="ficha-rapida" aria-label="Ficha rápida">\n<h2>Ficha rápida</h2>\n<dl>\n'
        + celdas
        + '\n</dl>\n<p class="fine">Resumen de los datos de esta ficha.</p>\n</section>\n'
    )


def cta_contextual(etiquetas):
    """El mismo destino que el CTA de arriba, medido con utm_content=abajo."""
    _, nombre, frase_arriba = destino_guia(etiquetas)
    if nombre.startswith("Alimenta"):
        frase = "Para la puesta, sigue con"
    elif frase_arriba.startswith("Para carne"):
        frase = "Para carne o doble propósito, sigue con la"
    else:
        frase = "Para esta raza, sigue con la"
    return f'<p class="gr-cta-guia">{frase} {enlace_guia(etiquetas, "abajo")}.</p>\n'


def insertar_cta(texto, etiquetas):
    cta = cta_contextual(etiquetas)
    for titulo in ("Cuidados, alimentación y alojamiento", "Cuidados y alojamiento", "Aptitud"):
        marca = f"<h2>{titulo}</h2>"
        inicio = texto.find(marca)
        if inicio < 0:
            continue
        siguiente = texto.find("<h2>", inicio + len(marca))
        if siguiente < 0:
            return texto + "\n" + cta
        return texto[:siguiente] + cta + texto[siguiente:]
    return texto + "\n" + cta


def faq_de(slug):
    datos = json.loads((FUENTE / "faq.json").read_text(encoding="utf-8"))
    pares = datos.get(slug) or []
    if not pares:
        return "", ""
    bloques = ["<section class=\"raza-faq\">\n<h2>Preguntas frecuentes</h2>"]
    for pregunta, respuesta in pares:
        bloques.append(f"<h3>{esc(pregunta)}</h3>\n<p>{esc(respuesta)}</p>")
    bloques.append("</section>\n")
    ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question", "name": pregunta,
            "acceptedAnswer": {"@type": "Answer", "text": respuesta},
        } for pregunta, respuesta in pares],
    }
    return "\n".join(bloques), json.dumps(ld, ensure_ascii=False)


def normalizar_imgs(html):
    """width y height ya presentes; decoding en todas; lazy salvo la primera."""
    imgs = list(re.finditer(r"<img\b[^>]*>", html))
    trozos = []
    ultimo = 0
    for i, coincidencia in enumerate(imgs):
        etiqueta = coincidencia.group(0)
        if not etiqueta.endswith(">"):
            raise SystemExit("img mal formada")
        if "width=" not in etiqueta or "height=" not in etiqueta:
            raise SystemExit("img sin medidas: " + etiqueta[:120])
        if "decoding=" not in etiqueta:
            etiqueta = etiqueta[:-1] + ' decoding="async">'
        if 'fetchpriority="high"' in etiqueta:
            etiqueta = re.sub(r"\sloading=\"lazy\"", "", etiqueta)
        elif i == 0:
            etiqueta = re.sub(r"\sloading=\"lazy\"", "", etiqueta)
        elif "loading=" not in etiqueta:
            etiqueta = etiqueta[:-1] + ' loading="lazy">'
        trozos.append(html[ultimo:coincidencia.start()])
        trozos.append(etiqueta)
        ultimo = coincidencia.end()
    return "".join(trozos) + html[ultimo:]


def _generar():
    if str(RAIZ / "blog") not in sys.path:
        sys.path.insert(0, str(RAIZ / "blog"))
    import generar
    return generar


def menu_comun(clave="razas"):
    """Menú común del sitio: rutas de raíz y aria-current en la sección de la ficha."""
    plantilla = (RAIZ / "blog" / "plantillas" / "menu.html").read_text(encoding="utf-8")
    if "<!-- menu:inicio -->" not in plantilla or "<!-- menu:fin -->" not in plantilla:
        raise SystemExit("la plantilla del menú no trae el bloque menu:inicio")
    return _generar().poner_actual(plantilla, clave)


def aplicar_versiones_activos(html):
    """site.js, boot.js, config.js y app.js usan VERSION_ACTIVOS, igual que el resto del sitio."""
    generar = _generar()
    pares = (
        ("css/estilo.css", generar.VERSION_ESTILO),
        ("js/boot.js", generar.VERSION_ACTIVOS),
        ("js/config.js", generar.VERSION_ACTIVOS),
        ("js/app.js", generar.VERSION_ACTIVOS),
        ("js/site.js", generar.VERSION_ACTIVOS),
    )
    for nombre, version in pares:
        html = re.sub(
            rf'((?:href|src)="(?:\.\./)*{re.escape(nombre)})(?:\?v=[^"]*)?"',
            rf'\1?v={version}"',
            html,
        )
    return html


def piezas_plantilla(clave="razas"):
    t = PLANTILLA.read_text(encoding="utf-8")
    cabecera = t[t.index('<body data-root="../">'):t.index('<main id="contenido">')]
    pie = t[t.index("</main>") + len("</main>"):]
    pie = pie.replace('<script src="../js/enfermedades.js"></script>\n', "")
    menu = menu_comun(clave)
    if not re.search(r"<!-- menu:inicio -->.*?<!-- menu:fin -->", cabecera, re.S):
        raise SystemExit("la plantilla de ficha no trae el bloque menu:inicio")
    cabecera = re.sub(
        r"<!-- menu:inicio -->.*?<!-- menu:fin -->",
        lambda _: menu,
        cabecera,
        count=1,
        flags=re.S,
    )
    head_fijo = t[t.index('<meta name="theme-color"'):t.index('<script type="application/ld+json">')]
    return (
        aplicar_versiones_activos(head_fijo),
        aplicar_versiones_activos(cabecera),
        aplicar_versiones_activos(pie),
    )


def bloque_menu(html):
    encontrado = re.search(r"<!-- menu:inicio -->.*?<!-- menu:fin -->", html, re.S)
    if not encontrado:
        raise SystemExit("falta el bloque menu:inicio")
    return encontrado.group(0)


def pagina(slug, datos, cuerpo, medio, dims, piezas, etiquetas, parecidas):
    head_fijo, cabecera, pie = piezas
    nombre = medio["nombre"]
    # h1/titulo/headline pueden sobreescribirse en medios.json (p. ej. New Hampshire,
    # cuyo título publicado no es el que daría la regla general).
    h1 = medio.get("h1") or (nombre if nombre.lower().startswith("gallina") else f"Gallina {nombre}")
    url = f"{SITIO}/razas/{slug}.html"
    titulo = titulo_seo(medio.get("titulo") or f"{h1}: puesta, peso y carácter | Granja Rentable")
    fecha = datos.get("fecha") or FECHA_DEFECTO
    desc = meta_desc(sin_marcado(intro(cuerpo)))
    img_abs = f"{SITIO}/img/razas/{archivo_foto(medio, slug)}"
    w, h = dims
    alt_og = medio["alt"]
    foto = (f'<figure class="enf-fig raza-foto">\n<img src="../img/razas/{archivo_foto(medio, slug)}" width="{w}" height="{h}" '
            f'alt="{esc(medio["alt"])}" fetchpriority="high" decoding="async" style="width:100%;height:auto;border-radius:12px">\n'
            f'<figcaption>{credito_html(medio["credito"])}</figcaption>\n</figure>')
    ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": medio.get("headline") or f"{h1}: ficha de raza", "description": desc, "inLanguage": "es",
        "image": img_abs, "datePublished": fecha, "dateModified": datos.get("actualizado") or fecha,
        "mainEntityOfPage": url,
        "author": {"@type": "Organization", "name": "Granja Rentable", "url": SITIO + "/"},
        "publisher": {"@type": "Organization", "name": "Granja Rentable", "url": SITIO + "/"},
    }
    migas = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Razas", "item": SITIO + "/razas.html"},
        {"@type": "ListItem", "position": 3, "name": nombre, "item": url}]}
    video = ""
    if medio.get("video"):
        video = (f'<h2>Vídeo de la {esc(nombre)}</h2>\n<figure class="enf-fig raza-video">\n'
                 f'<video controls muted playsinline preload="none" width="1280" height="720" '
                 f'poster="../img/razas/{slug}-poster.webp" aria-label="{esc(medio["video_alt"])}" '
                 f'style="width:100%;height:auto;border-radius:12px;background:#000">\n'
                 f'<source src="../img/razas/{slug}.mp4" type="video/mp4">\n</video>\n'
                 f'<figcaption>{esc(medio["video_alt"])}. {credito_html(medio["video_credito"], "Vídeo")}</figcaption>\n</figure>')
    texto = md_a_html(sin_notas_de_foto(cuerpo))
    texto = re.sub(
        r"<h2>Fotos</h2>\n(?=<h2>)",
        '<div class="raza-hueco" aria-hidden="true"></div>\n',
        texto,
        count=1,
    )
    # Anuncio antes de «Aptitud», como en las fichas publicadas.
    texto = texto.replace("<h2>Aptitud</h2>",
        "\n\n\n\n\n" + '<div class="anuncio-tercio" data-anuncio-tercio></div><h2>Aptitud</h2>', 1)
    texto = re.sub(r"(<h2>Aptitud</h2>\n<p>.*?</p>)", r"\1\n\n\n", texto, count=1, flags=re.S)
    # el vídeo va justo antes de «Seis apartados» (o antes de Fuentes si no existe);
    # el enlace a YouTube va justo después del vídeo (o con su propio H2 si no hay vídeo local)
    titulo_apartados = f"<h2>{esc(titulo_como_es(slug, nombre))}</h2>"
    texto = re.sub(r"<h2>Cómo es la [^<]+</h2>", titulo_apartados, texto, count=1)
    texto = texto.replace("<h2>Seis apartados de la raza</h2>", titulo_apartados, 1)
    marca = titulo_apartados if titulo_apartados in texto else "<h2>Seis apartados de la raza</h2>"
    bloque_video = ""
    if video:
        bloque_video = video
    if medio.get("youtube"):
        y = medio["youtube"]
        if y.get("externo"):
            corto = nombre.split(" (")[0]
            canal = f' Canal: {esc(y["canal"])}.' if y.get("canal") else ""
            yt = (
                f'<h2>Vídeo de la {esc(corto)}</h2>\n'
                f'<div class="raza-video-yt">\n'
                f'<iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{y["id"]}?rel=0" '
                f'title="{esc(y["titulo"])}" '
                f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen" '
                f'allowfullscreen></iframe>\n'
                f'<p><a href="https://www.youtube.com/watch?v={y["id"]}">{esc(y["titulo"])}</a>.{canal}</p>\n'
                f'</div>'
            )
            bloque_video = (bloque_video + "\n" + yt) if bloque_video else yt
        else:
            yt = (f'<p>También puedes ver nuestro vídeo sobre esta raza en YouTube: '
                  f'<a href="https://www.youtube.com/watch?v={y["id"]}">{esc(y["titulo"])}</a>.</p>')
            if bloque_video:
                bloque_video = bloque_video + "\n" + yt
            else:
                corto = nombre.split(" (")[0]
                bloque_video = f'<h2>Vídeo de la {esc(corto)}</h2>\n' + yt
    if bloque_video:
        texto = texto.replace(marca, bloque_video + "\n" + marca, 1) if marca in texto else texto + "\n" + bloque_video
    segundo = ""
    if medio.get("youtube") and not medio["youtube"].get("externo"):
        y = medio["youtube"]
        segundo = banner_foto("banner-youtube-1200x300.webp", ALT_YOUTUBE, f'https://www.youtube.com/watch?v={y["id"]}')
    else:
        segundo = banner_foto("banner-premium-1200x300.webp", ALT_PREMIUM, "../premium.html")
    texto = insertar_cta(texto, etiquetas)
    faq_html, faq_ld = faq_de(slug)
    relacionadas = ""
    if seccion(cuerpo, ["Color del huevo"]):
        relacionadas = '<p><a href="huevos-por-color.html">Esta raza en la guía Huevos por color</a>.</p>\n'
    if parecidas:
        items = "".join(f'<li><a href="{esc(otro)}.html">{esc(nombre)}</a></li>' for otro, nombre in parecidas)
        relacionadas += f'<h2>Razas parecidas</h2>\n<p>Comparten aptitud o color de huevo con esta ficha. El dato sale de sus propias fichas.</p>\n<ul>\n{items}\n</ul>'
    criaderos_href = esc(medio.get("criaderos_href", "../criaderos.html"))
    botones = f'<a class="btn sec" href="{criaderos_href}">Dónde conseguirla</a> <a class="btn sec" href="../razas.html">Ver todas las razas</a>'
    if medio.get("comparar"):
        botones += f' <a class="btn sec" href="../razas.html?raza1={esc(slug)}#comparar-razas">Comparar esta raza</a>'
    if medio.get("test"):
        botones += ' <a class="btn sec" href="../test-razas.html">Hacer el test</a>'
    botones += ' <a class="btn gold" href="../curso.html">Ir al curso gratis</a>'
    pagina_html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img_abs}">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta property="og:locale" content="es_419">
<meta property="og:image:alt" content="{esc(alt_og)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(titulo)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img_abs}">
{head_fijo}<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(migas, ensure_ascii=False)}
</script>
{('<script type="application/ld+json">' + faq_ld + '</script>') if faq_ld else ''}
<link rel="stylesheet" href="../css/ofertas.css?v=20261112">
</head>
{cabecera}<main id="contenido">
<nav class="enf-migas" aria-label="Ruta"><ol>
<li><a href="../index.html">Inicio</a></li>
<li><a href="../razas.html">Razas</a></li>
<li aria-current="page">{esc(nombre)}</li>
</ol></nav>
<article class="enf-lectura raza-ficha">
<h1>{esc(h1)}</h1>
{ficha_rapida_html(cuerpo)}
{cta_guia(etiquetas)}
{segundo}
{foto}{galeria_html(medio)}
{texto}
{faq_html}{relacionadas}
<section class="panel" aria-labelledby="prepara-tu-lote">
<h2 id="prepara-tu-lote">Prepara tu lote antes de comprar aves</h2>
<p>Después de comparar la raza, organiza la instalación y el manejo de tu granja.</p>
<ul>
<li><a href="../guia-espacio.html">Planifica el espacio y el alojamiento</a> según las aves que vas a mantener.</li>
<li><a href="../blog/agua-gallinas-ponedoras-bebederos.html">Revisa el suministro de agua y los bebederos</a> antes de instalar el lote.</li>
<li>Si buscas producir huevos, <a href="../blog/cuanto-cuesta-producir-docena-huevos.html">calcula el coste de tu docena</a> con los datos de tu granja.</li>
</ul>
</section>
<p class="enf-aviso">Información orientativa sobre la raza. Para salud, vacunas o tratamientos, consulta a un veterinario.</p>
<p>{botones}</p>
</article>


</main>{pie}"""
    return normalizar_imgs(pagina_html).replace("</body>",
        '<script defer src="../js/ofertas.js?v=20261117banners"></script>\n<script defer src="../js/registro-banners.js?v=20261117banners"></script>\n</body>', 1)


FILTRO_RAZAS = [["puesta","Con aptitud de puesta"],["carne","Orientadas a carne"],["doble","Doble propósito"],["color","Huevos azules o verdes"],["video","Con vídeo"],["ornamental","Con aptitud ornamental"],["marron-oscuro","Huevos marrón oscuro destacados"],["espanola","Razas españolas y autóctonas"]]

def datos_catalogo(cuerpo, con_video, uso_ornamental=False, huevo_marron_oscuro=False):
    partes = dict(re.findall(r"^## ([^\n]+)\n+([^\n]+)", cuerpo, re.M))
    origen = partes.get("Origen") or partes.get("Origen e historia", "")
    aptitud = partes.get("Aptitud") or partes.get("Para qué sirve", "")
    color = partes.get("Color del huevo") or partes.get("Puesta", "")
    puesta = partes.get("Puesta anual", "")
    texto = re.sub(r"\[\d+\]", "", " ".join((origen, aptitud, color, puesta)))
    apt = aptitud.lower()
    tags = set()
    if re.search(r"^huevo[.:]|^ponedora\b|sobre todo huevo|uso principal en huevos?|sobre todo por (?:la puesta|su huevo)|acento en el huevo", apt):
        tags.add("puesta")
    if re.search(r"^carne[.:]|sobre todo carne|principalmente carne|acento en la carne|uso principal en carne|orientada a la carne|destaca como ave de carne", apt):
        tags.add("carne")
    if re.search(r"doble (?:propósito|aptitud)|principalmente carne.+también huevo", apt):
        tags.add("doble")
    if re.search(r"\b(?:azul(?:es)?|verd(?:e|es)|oliva)\b", color.lower()):
        tags.add("color")
    if con_video:
        tags.add("video")
    if uso_ornamental:
        tags.add("ornamental")
    if huevo_marron_oscuro:
        tags.add("marron-oscuro")
    if raza_espanola(origen):
        tags.add("espanola")
    return " ".join(texto.split()), [tag for tag, _ in FILTRO_RAZAS if tag in tags]


def buscador_y_indice(items, ejemplo, etiqueta, recuentos=None):
    recuentos = recuentos or {}
    opciones = [("", "Todas las razas", len(items))] + [(valor, nombre, recuentos.get(valor, 0)) for valor, nombre in FILTRO_RAZAS]
    etiquetas = "".join(f'<option value="{esc(v)}">{esc(n)} ({total})</option>' for v, n, total in opciones)
    filtros = '<label class="fichas-filtro" for="filtrar-ficha">Filtrar por<select id="filtrar-ficha" data-fichas-filtro aria-controls="lista-fichas" aria-describedby="nota-filtros">' + etiquetas + '</select></label>\n<p class="fine" id="nota-filtros">Las cifras indican el total antes de buscar por palabra. El color del huevo puede variar según la línea.</p>'
    enlaces = "\n".join(f'<li><a href="{esc(ruta)}">{esc(nombre)}</a></li>' for ruta, nombre in items)
    return f"""<form class="panel fichas-buscador" role="search" aria-label="Buscar fichas por nombre o características" data-fichas-buscar hidden>
<label for="buscar-ficha">Buscar por nombre o características</label>
<div class="fichas-buscador-campos"><input id="buscar-ficha" type="search" placeholder="Por ejemplo: {esc(ejemplo)}" autocomplete="off" aria-controls="lista-fichas" aria-describedby="resultado-fichas"><button class="btn sec" type="button" data-fichas-limpiar>Mostrar todas</button></div>
{filtros}
<p id="resultado-fichas" role="status" aria-live="polite" aria-atomic="true"></p>
<p data-fichas-vacio hidden>No hay fichas que coincidan. Prueba con menos palabras o pulsa «Mostrar todas».</p>
</form>
<details class="panel ficha-indice">
<summary>{esc(etiqueta)}</summary>
<nav aria-label="{esc(etiqueta)}"><ul>
{enlaces}
</ul></nav>
</details>
"""


def comparador_html(fichas, medios):
    datos = {}
    for slug, _, cuerpo in sorted(fichas, key=lambda f: medios[f[0]]["nombre"].lower()):
        partes = dict(re.findall(r"^## ([^\n]+)\n+([^\n]+)", cuerpo, re.M))

        def limpio(texto):
            return re.sub(r"\s+([,.;])", r"\1", " ".join(re.sub(r"\[\d+\]", "", texto).split()))

        origen = partes.get("Origen") or partes.get("Origen e historia", "")
        aptitud = partes.get("Aptitud") or partes.get("Para qué sirve", "")
        color = partes.get("Color del huevo", "")
        puesta = partes.get("Puesta anual") or partes.get("Puesta", "")
        datos[slug] = [medios[slug]["nombre"], resumen(origen, 160), limpio(aptitud), limpio(color),
                       limpio(puesta), celda_peso(seccion(cuerpo, ["Peso"])),
                       resumen(seccion(cuerpo, ["Temperamento", "Carácter"]), 180),
                       resumen(seccion(cuerpo, ["Clima"]), 180)]
    opciones = "".join(f'<option value="{esc(slug)}">{esc(ficha[0])}</option>' for slug, ficha in datos.items())
    datos_json = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f"""<details class="panel razas-comparador" id="comparar-razas" data-comparar-razas>
<summary>Comparar hasta tres razas de gallinas</summary>
<p>Compara puesta, color, peso adulto, carácter y clima. Las cifras vienen de cada ficha: son referencias, no una prueba en las mismas condiciones ni una garantía de puesta. «Sin dato en la ficha» no equivale a cero.</p>
<p class="razas-comparador-ejemplos"><strong>Ejemplos:</strong>
<a href="?raza1=leghorn&amp;raza2=rhode-island-red#comparar-razas">Leghorn y Rhode Island Red</a> ·
<a href="?raza1=araucana&amp;raza2=marans&amp;raza3=leghorn#comparar-razas">Azul, chocolate y blanco</a> ·
<a href="?raza1=gallina-extremena-azul&amp;raza2=andaluza-azul#comparar-razas">Extremeña Azul y Andaluza azul</a></p>
<form action="razas.html#comparar-razas" method="get" hidden><div class="razas-comparador-campos">
<label for="comparar-primera">Primera raza<select id="comparar-primera" name="raza1" required><option value="">Selecciona una raza</option>{opciones}</select></label>
<label for="comparar-segunda">Segunda raza<select id="comparar-segunda" name="raza2" required><option value="">Selecciona una raza</option>{opciones}</select></label>
<label for="comparar-tercera">Tercera raza (opcional)<select id="comparar-tercera" name="raza3"><option value="">Sin tercera raza</option>{opciones}</select></label>
</div><div class="razas-comparador-acciones"><button class="btn sec" type="submit">Comparar</button>
<button class="btn sec" type="button" data-comparar-copiar hidden>Copiar enlace</button></div></form>
<p data-comparar-estado role="status" aria-live="polite"></p>
<div class="razas-comparador-resultados" data-comparar-resultados role="region" aria-label="Comparación de las razas elegidas" tabindex="0"></div>
<p class="fine"><a href="#comparar-catalogo">Ver la tabla de todo el catálogo</a>.</p>
<script type="application/json" data-comparar-datos>{datos_json}</script>
</details>
"""


def raza_espanola(origen):
    """Solo si el origen de la ficha sitúa la raza en España o en el catálogo del MAPA."""
    t = origen.lower()
    if re.search(r"autóctona de cuba", t):
        return False
    # Una ficha puede citar el MAPA precisamente para decir que la raza no está en el listado.
    if re.search(r"no (?:figura|aparece|está|consta).{0,140}(?:\bmapa\b|catálogo)", t):
        return False
    if re.search(r"ministerio de agricultura|\bmapa\b|catálogo oficial de razas|gallina española|razas españolas", t):
        return True
    if re.search(r"autóctona", t) and re.search(
        r"país vasco|galicia|cataluña|asturias|sevilla|utrera|penedès|pontevedra|mallorca|menorca|ibiza|eivissa|murcia|sobrarbe|andaluc",
        t,
    ):
        return True
    return bool(re.match(r"\s*españa\b", t))


def seccion(cuerpo, nombres):
    for nombre in nombres:
        m = re.search(rf"^## {re.escape(nombre)}\n+(.+?)(?=\n## |\Z)", cuerpo, re.S | re.M)
        if m:
            return m.group(1).strip()
    return ""


def resumen(texto, n=120):
    if not texto:
        return "—"
    t = re.sub(r"\[\d+\]", "", texto)
    t = re.sub(r"^[-*]\s+", "", t, flags=re.M)
    t = " ".join(t.split())
    if not t:
        return "—"
    corte = re.match(r".{12,}?[.!?](?:\s|$)", t)
    s = corte.group(0).strip() if corte else t
    if len(s) > n:
        s = s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return s


def celda_peso(texto):
    if not texto:
        return "—"
    limpio = re.sub(r"\[\d+\]", "", texto)
    lineas = [re.sub(r"^[-*]\s+", "", ln).strip() for ln in limpio.splitlines() if ln.strip()]
    utiles = [ln for ln in lineas if re.search(r"gallina|gallo|\d", ln, re.I)]
    if not utiles:
        return resumen(limpio)
    pares = " / ".join(utiles[:2])
    return pares if len(pares) <= 165 else pares[:165].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def tabla_catalogo(fichas, medios):
    filas = []
    for slug, _, cuerpo in sorted(fichas, key=lambda f: medios[f[0]]["nombre"].lower()):
        color = resumen(seccion(cuerpo, ["Color del huevo"]))
        peso = celda_peso(seccion(cuerpo, ["Peso"]))
        caracter = resumen(seccion(cuerpo, ["Temperamento", "Carácter"]))
        clima = resumen(seccion(cuerpo, ["Clima"]))
        aptitud = resumen(seccion(cuerpo, ["Aptitud", "Para qué sirve"]))
        filas.append(
            "<tr>"
            f'<th scope="row"><a href="razas/{slug}.html">{esc(medios[slug]["nombre"])}</a></th>'
            f"<td>{esc(color)}</td><td>{esc(peso)}</td><td>{esc(caracter)}</td>"
            f"<td>{esc(clima)}</td><td>{esc(aptitud)}</td></tr>"
        )
    return (
        '<div id="comparar-catalogo">\n'
        '<h2 id="comparar-catalogo-titulo">Comparar todo el catálogo</h2>\n'
        '<p>Color del huevo, peso, carácter, clima y aptitud, copiados de cada ficha. Donde la ficha no lo dice, la celda queda en «—».</p>\n'
        '<p id="comparar-catalogo-aviso">Desliza para ver las seis columnas. Con el teclado, selecciona la tabla con Tab y usa las flechas.</p>\n'
        '<div class="razas-tabla-wrap" role="region" aria-labelledby="comparar-catalogo-titulo" aria-describedby="comparar-catalogo-aviso" tabindex="0">\n'
        '<table class="razas-tabla">\n<thead><tr><th>Raza</th><th>Color del huevo</th><th>Peso</th><th>Carácter</th><th>Clima</th><th>Aptitud</th></tr></thead>\n'
        "<tbody>\n" + "\n".join(filas) + "\n</tbody>\n</table>\n</div>\n</div>\n"
        '<aside class="gr-oferta-texto" aria-label="Guías y Premium">\n'
        '<p><strong>Guías en PDF, 3 USD cada una.</strong> Pienso propio, ponedoras y cómo empezar.</p>\n'
        '<p><a class="btn gold" href="/ebooks/">Ver las guías</a></p>\n'
        '<p><strong>Asesoramiento Premium, 29 €.</strong> Un mes y 10 consultas por escrito. No sustituye al veterinario.</p>\n'
        '<p><a class="btn sec" href="/ebooks/#asesoramiento">Ver el Premium</a></p>\n'
        "</aside>\n"
    )


def perfil_test(slug, medio, cuerpo, etiquetas):
    clima = seccion(cuerpo, ["Clima"]).lower()
    temper = seccion(cuerpo, ["Temperamento", "Carácter"]).lower()
    peso = seccion(cuerpo, ["Peso"])
    kg = None
    m = re.search(r"gallina[^.]{0,80}?(\d+(?:[.,]\d+)?)\s*kg", peso, re.I)
    if m:
        kg = float(m.group(1).replace(",", "."))
    calor = frio = None
    if clima:
        no_calor = bool(re.search(r"no (?:aguanta|destaca|conviene).{0,30}calor|mal el calor", clima))
        no_frio = bool(re.search(r"no (?:aguanta|destaca|conviene).{0,30}fr[ií]o|mal el fr[ií]o", clima))
        calor = bool(re.search(r"calor", clima)) and not no_calor
        frio = bool(re.search(r"fr[ií]o|invierno", clima)) and not no_frio
    return {
        "id": slug,
        "n": medio["nombre"],
        "u": f"razas/{slug}.html",
        "d": meta_desc(sin_marcado(intro(cuerpo)), 160),
        "tags": etiquetas,
        "calor": calor,
        "frio": frio,
        "mansa": bool(re.search(r"mansa|tranquila|d[oó]cil|apacible", temper)) if temper else None,
        "nerviosa": bool(re.search(r"nerviosa|voladora", temper)) if temper else None,
        "pesada": None if kg is None else kg >= 2.5,
    }


def parecidas_de(fichas, medios):
    info = {}
    for slug, _, cuerpo in fichas:
        _, etiquetas = datos_catalogo(
            cuerpo, False, medios[slug].get("uso_ornamental"), medios[slug].get("huevo_marron_oscuro"))
        info[slug] = set(etiquetas) - {"video", "espanola"}
    salida = {}
    for slug, tags in info.items():
        if not tags:
            salida[slug] = []
            continue
        orden = sorted(
            ((len(tags & otras), otro) for otro, otras in info.items() if otro != slug and tags & otras),
            key=lambda x: (-x[0], medios[x[1]]["nombre"].lower()),
        )
        salida[slug] = [(otro, medios[otro]["nombre"]) for _, otro in orden[:3]]
    return salida


def frase_color(texto):
    t = re.sub(r"\[\d+\]", "", texto)
    t = " ".join(t.split())
    partes = re.findall(r".+?[.!?](?:\s|$)", t)
    if not partes:
        return t[:200]
    elegido = partes[0]
    if len(partes) > 1 and len(elegido) + len(partes[1]) <= 220:
        elegido += partes[1]
    return elegido.strip()


def grupos_de_color(texto):
    """Clasifica solo con las palabras de la sección «Color del huevo»."""
    t = texto.lower()
    grupos = []
    if re.search(r"azul|verde|\boliva\b", t):
        grupos.append("azul")
    if re.search(r"marr[oó]n (?:muy )?oscuro|chocolate|rojizo oscuro|de claro a oscuro", t):
        grupos.append("oscuro")
    sin_oscuro = re.sub(r"marr[oó]n (?:muy )?oscuro|marr[oó]n rojizo oscuro", "", t)
    if re.search(r"marr[oó]n|moreno", sin_oscuro) or re.search(r"de marr[oó]n oscuro a ", t):
        grupos.append("marron")
    if re.search(r"crema|ocre|cremos|rosad", t):
        grupos.append("crema")
    sin_cremoso = re.sub(r"blanc[oa]s? cremos", "", t)
    if re.search(r"\bblanc[oa]s?\b", sin_cremoso):
        grupos.append("blanco")
    return grupos


GRUPOS_COLOR = (
    ("azul", "Azul o verde", "La ficha habla de cáscara azul, verde u oliva."),
    ("oscuro", "Marrón oscuro", "La ficha habla de marrón oscuro, chocolate, rojizo oscuro o de un marrón de claro a oscuro."),
    ("marron", "Marrón", "La ficha habla de marrón, marrón claro, moreno, o de una gama que sale del marrón oscuro hacia un tono más claro."),
    ("crema", "Crema", "La ficha habla de crema, ocre, rosado, matiz rosado o blanco cremoso."),
    ("blanco", "Blanco", "La ficha habla de cáscara blanca."),
)


def bloque_latam(fichas, medios):
    """Fichas regionales y enlaces al directorio donde existe la sección del país."""
    cuerpos = {slug: cuerpo for slug, _, cuerpo in fichas}
    entradas = (
        ("araucana", ("Chile.", "Kollonca", "Ketro"), "Chile: conoce la Kollonca, la Ketro y la Araucana de estándar internacional.", ("criaderos.html#chile", "Criaderos publicados en Chile")),
        ("cubalaya", ("autóctona de Cuba",), "La ficha la describe como la gallina autóctona de Cuba.", None),
        ("cuello-desnudo", ("América Latina", "México"), "La ficha habla de gallinas criollas de cuello desnudo en México y de su interés en América Latina.", ("criaderos.html#mexico", "Criaderos publicados en México")),
    )
    items = []
    for slug, exigencias, frase, enlace in entradas:
        cuerpo = cuerpos[slug]
        for exigencia in exigencias:
            if exigencia not in cuerpo:
                raise SystemExit(f"latam: {slug} ya no contiene «{exigencia}»")
        nombre = medios[slug]["nombre"]
        extra = (
            f' <a href="{enlace[0]}">{esc(enlace[1])}</a>.'
            if enlace else
            " El directorio de criaderos no tiene una sección de Cuba." if slug == "cubalaya" else ""
        )
        items.append(f'<li><a href="razas/{slug}.html">{esc(nombre)}</a>. {esc(frase)}{extra}</li>')
    brasil = (
        ("canela-preta", "Brasil, estado de Piauí", "Piauí: de doble propósito, con cáscaras de varios colores."),
        ("caneluda-do-catole", "Brasil, sudoeste del estado de Bahía", "Bahía: de patas largas, con huevos de mayor peso que los de la Peloco en un estudio."),
        ("peloco", "Brasil, sudoeste de Bahía", "Bahía: de doble propósito, con emplume juvenil más tardío."),
        ("indio-gigante", "Brasil.", "Brasil: la ficha cita una altura y un peso mínimos del estándar de la ABRACIG."),
    )
    for slug, origen, frase in brasil:
        if origen not in cuerpos.get(slug, ""):
            raise SystemExit(f"latam: origen no verificado en la ficha {slug}")
        items.append(f'<li><a href="razas/{slug}.html">{esc(medios[slug]["nombre"])}</a>. {esc(frase)}</li>')
    return (
        '<section id="latinoamerica">\n'
        '<h2>Razas de interés en Latinoamérica</h2>\n'
        '<p>Explora gallinas criollas de Brasil y aves de interés para criar en Chile, Cuba y México. Cada ficha distingue los rasgos documentados de los datos que faltan.</p>\n'
        '<ul>\n' + "\n".join(items) + "\n</ul>\n"
        '<p><a class="btn sec" href="?raza1=canela-preta&amp;raza2=caneluda-do-catole&amp;raza3=peloco#comparar-razas">'
        'Comparar las tres gallinas criollas de Brasil</a></p>\n</section>\n'
    )


def pagina_colores(fichas, medios, dims, piezas):
    head_fijo, cabecera, pie = piezas
    url = f"{SITIO}/razas/huevos-por-color.html"
    titulo = "Huevos por color: razas de gallina | Granja Rentable"
    desc = "Razas según el color de huevo de su ficha: azul o verde, marrón oscuro, marrón, crema y blanco. El tono varía."
    clasificadas = {clave: [] for clave, _, _ in GRUPOS_COLOR}
    for slug, _, cuerpo in fichas:
        color = seccion(cuerpo, ["Color del huevo"])
        if medios[slug].get("sin_color_documentado"):
            if color:
                raise SystemExit(f"{slug}: revisar marca de color no documentado")
            continue
        if not color:
            raise SystemExit(f"{slug}: sin sección Color del huevo")
        grupos = grupos_de_color(color)
        if not grupos:
            raise SystemExit(f"{slug}: el color del huevo no entra en ningún grupo: {color[:80]}")
        frase = frase_color(color)
        for grupo in grupos:
            clasificadas[grupo].append((slug, frase))
    secciones = []
    fotos_usadas = set()
    razas_visibles = {}
    for clave, nombre, nota in GRUPOS_COLOR:
        filas = sorted(clasificadas[clave], key=lambda x: medios[x[0]]["nombre"].lower())
        # Una raza puede figurar en varios colores. Conservar su primera posición visible.
        for slug, _ in filas:
            razas_visibles.setdefault(slug, medios[slug]["nombre"])
        items = "\n".join(
            f'<li><a href="{esc(slug)}.html">{esc(medios[slug]["nombre"])}</a>. {esc(frase)}</li>'
            for slug, frase in filas
        )
        foto = ""
        for slug, _ in filas:
            if slug in fotos_usadas:
                continue
            fotos_usadas.add(slug)
            w, h = dims[slug]
            medio = medios[slug]
            foto = (
                f'<figure>\n<img src="../img/razas/{archivo_foto(medio, slug)}" width="{w}" height="{h}" '
                f'alt="{esc(medio["alt"])}" loading="lazy" decoding="async">\n'
                f'<figcaption>{credito_html(medio["credito"])}</figcaption>\n</figure>\n'
            )
            break
        extra = ""
        if clave == "azul":
            extra = '<p>Más contexto en el artículo <a href="../blog/huevos-azules-verdes-razas.html">Gallinas que ponen huevos azules y verdes</a>.</p>\n'
        secciones.append(
            f'<section id="color-{clave}">\n<h2>{esc(nombre)}</h2>\n<p>{esc(nota)}</p>\n{extra}{foto}<ul>\n{items}\n</ul>\n</section>'
        )
    elementos = [
        {"@type": "ListItem", "position": i, "name": nombre, "url": f"{SITIO}/razas/{slug}.html"}
        for i, (slug, nombre) in enumerate(razas_visibles.items(), start=1)
    ]
    ld = {
        "@context": "https://schema.org", "@type": "ItemList",
        "name": "Huevos por color",
        "numberOfItems": len(elementos),
        "itemListElement": elementos,
    }
    migas = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Razas", "item": SITIO + "/razas.html"},
        {"@type": "ListItem", "position": 3, "name": "Huevos por color", "item": url},
    ]}
    cuerpo = "\n".join(secciones)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITIO}/img/og-default.jpg">
<meta property="og:locale" content="es_419">
<meta property="og:image:alt" content="Gallinas picoteando en la hierba al aire libre">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(titulo)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITIO}/img/og-default.jpg">
<meta name="twitter:image:alt" content="Gallinas picoteando en la hierba al aire libre">
{head_fijo}<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(migas, ensure_ascii=False)}
</script>
<link rel="stylesheet" href="../css/ofertas.css?v=20261112">
</head>
{cabecera}<main id="contenido" class="huevo-color">
<nav class="enf-migas" aria-label="Ruta"><ol>
<li><a href="../index.html">Inicio</a></li>
<li><a href="../razas.html">Razas</a></li>
<li aria-current="page">Huevos por color</li>
</ol></nav>
<h1>Huevos por color</h1>
<p>Cada raza aparece con el color que dice su propia ficha. Una misma raza puede salir en más de un apartado cuando la ficha describe una gama.</p>
<p class="fine">El tono varía según la línea, la edad y la época de puesta. El color de la ficha es una tendencia, no el color de cada huevo.</p>
<p class="gr-cta-guia">Para cuidar la puesta, la guía es <a href="../ebooks/#alimenta-ponedoras">Alimenta bien a tus ponedoras</a>, a 3,00 USD en la página de ebooks.</p>
{cuerpo}
</main>
{pie}"""


def bloque_hub(fichas, medios, dims):
    tarjetas = []
    recuentos = {valor: 0 for valor, _ in FILTRO_RAZAS}
    for slug, datos, cuerpo in sorted(fichas, key=lambda f: medios[f[0]]["nombre"].lower()):
        m = medios[slug]
        extra = " · con vídeo" if m.get("video") or m.get("youtube") else ""
        texto, etiquetas = datos_catalogo(cuerpo, bool(m.get("video") or m.get("youtube")), m.get("uso_ornamental"), m.get("huevo_marron_oscuro"))
        for categoria in etiquetas:
            recuentos[categoria] += 1
        clases = " ".join(etiquetas)
        marca = '<p class="raza-etiqueta">Raza española y autóctona</p>\n' if "espanola" in etiquetas else ""
        w, h = dims[slug]
        media = (f'<figure>\n<a href="razas/{slug}.html"><img src="img/razas/{archivo_foto(m, slug)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(m["alt"])}"></a>\n'
                 f'<figcaption>{credito_html(m["credito"])}</figcaption>\n</figure>\n')
        tarjetas.append(
            f'<article class="raza" data-fichas-texto="{esc(texto)}" data-fichas-etiquetas="{esc(clases)}">\n<div class="raza-media">{media}</div>\n'
            f'<div class="raza-body">\n<h3><a href="razas/{slug}.html">{esc(m["nombre"])}</a></h3>\n{marca}'
            f'<p>{en_linea(meta_desc(intro(cuerpo), 140))}</p>\n'
            f'<p class="fine"><a href="razas/{slug}.html" aria-label="Ver la ficha{extra} de {esc(m["nombre"])}">Ver la ficha{extra}</a></p>\n</div>\n</article>')
    return ('<!-- razas:inicio -->\n<section id="razas-gallinas">\n\n\n\n\n\n<div class="anuncio-tercio" data-anuncio-tercio></div>'
            f'<h2>Razas de gallinas: {len(fichas)} fichas</h2>\n'
            '<p>Origen, aptitud, peso, puesta, color del huevo, carácter y clima de cada raza, con sus fuentes. '
            'Las características son tendencias de raza, no garantías para cada ave. Una misma raza puede aparecer en varios filtros si tiene más de un uso.</p>\n'
            '<p><a href="razas/huevos-por-color.html">Guía de huevos por color</a>: azul o verde, marrón oscuro, marrón, crema y blanco, según lo que dice cada ficha.</p>\n'
            '<p class="gr-comparativas-razas">Comparativas de razas por objetivo: <a href="razas/mejores-razas-clima-calido.html">Mejores razas de gallinas para clima cálido</a> · <a href="razas/mejores-razas-doble-proposito.html">Mejores razas de gallinas de doble propósito</a> · <a href="razas/mejores-razas-patio-pequeno.html">Mejores razas de gallinas para patio pequeño</a>.</p>\n'
            + bloque_latam(fichas, medios)
            + '<p class="gr-banner-foto"><a href="razas.html"><img src="img/banners/razas/banner-raza-1200x300.webp" alt="' + esc(ALT_RAZA) + '" width="1200" height="300" loading="lazy" decoding="async"></a></p>\n'
            + buscador_y_indice([(f"razas/{slug}.html", medios[slug]["nombre"]) for slug, _, _ in sorted(fichas, key=lambda f: medios[f[0]]["nombre"].lower())], "doble propósito", "Ir directamente a una raza", recuentos)
            + comparador_html(fichas, medios)
            + tabla_catalogo(fichas, medios)
            + '<div id="lista-fichas" class="raza-grid" data-fichas-lista>\n' + "\n".join(tarjetas) + '\n</div>\n</section>\n<!-- razas:fin -->')


def completar_fichas_rapidas(fichas):
    """Inserta la ficha rápida del generador donde la página publicada aún no la tiene."""
    n = 0
    for slug, _, cuerpo in fichas:
        ruta = RAIZ / "razas" / f"{slug}.html"
        if not ruta.is_file():
            continue
        html = ruta.read_text(encoding="utf-8")
        if "<h2>Ficha rápida</h2>" in html:
            continue
        bloque = ficha_rapida_html(cuerpo)
        if "<h2>Ficha rápida</h2>" not in bloque:
            raise SystemExit(f"{slug}: la ficha rápida salió vacía")
        nuevo, veces = re.subn(
            r"(<h1>[^<]*</h1>\n)",
            lambda m, bloque=bloque: m.group(1) + bloque,
            html,
            count=1,
        )
        if veces != 1:
            raise SystemExit(f"{slug}: no se pudo insertar la ficha rápida")
        ruta.write_text(nuevo, encoding="utf-8")
        n += 1
    return n


def actualizar_hub(fichas, medios, dims):
    """Sustituye el catálogo de razas.html y deja el bloque menu:inicio como estaba."""
    hub = RAIZ / "razas.html"
    t = hub.read_text(encoding="utf-8")
    menu = bloque_menu(t)
    for patron in (
        r"(Razas de gallinas y gallos: )\d+( fichas)",
        r"(Gallinas: )\d+( fichas)",
        r"(Ir a las )\d+( fichas de razas de gallinas)",
    ):
        t = re.sub(patron, lambda m, total=len(fichas): f"{m[1]}{total}{m[2]}", t)
    bloque = bloque_hub(fichas, medios, dims)
    if "<!-- razas:inicio -->" not in t:
        raise SystemExit("razas.html no tiene el bloque razas:inicio")
    t = re.sub(r"<!-- razas:inicio -->.*?<!-- razas:fin -->", lambda _: bloque, t, count=1, flags=re.S)
    if bloque_menu(t) != menu:
        raise SystemExit("el catálogo iba a cambiar el menú")
    hub.write_text(t, encoding="utf-8")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    solo_catalogo = "--solo-catalogo" in argv
    medios = json.loads((FUENTE / "medios.json").read_text(encoding="utf-8"))
    from PIL import Image
    fichas, errores = [], []
    for ruta in sorted((FUENTE / "fichas").glob("*.md")):
        datos, cuerpo = frontmatter(ruta.read_text(encoding="utf-8"))
        slug = datos["slug"]
        if slug not in medios:
            errores.append(f"{slug}: sin medios"); continue
        if PROHIBIDO.search(cuerpo):
            errores.append(f"{slug}: texto con dosis o tratamiento")
        if slug == "wyandotte" and re.search(r"dorad", cuerpo, re.I):
            errores.append("wyandotte: no se llama «dorada»")
        img = RAIZ / "img" / "razas" / foto_nombre(medios[slug], slug)
        if not img.is_file():
            errores.append(f"{slug}: falta {img.name}")
        if medios[slug].get("video"):
            for n in (f"{slug}.mp4", f"{slug}-poster.webp"):
                if not (RAIZ / "img" / "razas" / n).is_file():
                    errores.append(f"{slug}: falta {n}")
        fichas.append((slug, datos, cuerpo))
    if errores:
        print("\n".join(errores)); sys.exit(1)
    dims = {s: Image.open(RAIZ / "img" / "razas" / archivo_foto(medios[s], s)).size for s, _, _ in fichas}
    if solo_catalogo:
        añadidos = completar_fichas_rapidas(fichas)
        actualizar_hub(fichas, medios, dims)
        print(f"{len(fichas)} fichas en el catálogo; ficha rápida añadida en {añadidos}")
        return
    piezas = piezas_plantilla()
    relacionadas = parecidas_de(fichas, medios)
    perfiles = []
    (RAIZ / "razas").mkdir(exist_ok=True)
    for slug, datos, cuerpo in fichas:
        _, etiquetas = datos_catalogo(cuerpo, bool(medios[slug].get("video") or medios[slug].get("youtube")), medios[slug].get("uso_ornamental"), medios[slug].get("huevo_marron_oscuro"))
        perfiles.append(perfil_test(slug, medios[slug], cuerpo, etiquetas))
        (RAIZ / "razas" / f"{slug}.html").write_text(
            pagina(slug, datos, cuerpo, medios[slug], dims[slug], piezas, etiquetas, relacionadas[slug]), encoding="utf-8")
    (RAIZ / "razas" / "huevos-por-color.html").write_text(
        pagina_colores(fichas, medios, dims, piezas), encoding="utf-8")
    (RAIZ / "js" / "test-razas-datos.js").write_text(
        "window.GR_TEST_RAZAS = " + json.dumps(perfiles, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    actualizar_hub(fichas, medios, dims)
    sm = RAIZ / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    fechas_existentes = dict(re.findall(
        rf"<loc>{re.escape(SITIO)}/razas/([^<]+)\.html</loc><lastmod>([^<]+)</lastmod>", s))
    s = re.sub(r"\s*<url><loc>https://granjarentable.com/razas/[^<]*</loc>.*?</url>", "", s)
    # La fecha del comparador no sustituye la modificación de cada ficha.
    entradas = []
    for slug, datos, _ in fichas:
        modificada = datos.get("actualizado") or datos.get("fecha") or FECHA_DEFECTO
        lastmod = max(fechas_existentes.get(slug, ""), modificada)
        entradas.append(f"<url><loc>{SITIO}/razas/{slug}.html</loc><lastmod>{lastmod}</lastmod></url>")
    nuevas = "\n".join(entradas)
    fecha_colores = fechas_existentes.get("huevos-por-color", FECHA_HUB)
    nuevas = f"<url><loc>{SITIO}/razas/huevos-por-color.html</loc><lastmod>{fecha_colores}</lastmod></url>\n" + nuevas
    nuevas = "".join(f"<url><loc>{SITIO}/razas/mejores-razas-{x}.html</loc><lastmod>2026-12-15</lastmod></url>\n" for x in ("clima-calido", "doble-proposito", "patio-pequeno")) + nuevas
    s = re.sub(r"(<url><loc>https://granjarentable\.com/razas\.html</loc><lastmod>)([^<]*)(</lastmod></url>)",
               lambda m: m[1] + max(m[2], FECHA_HUB) + m[3], s, count=1)
    s = re.sub(r"(<url><loc>https://granjarentable.com/razas.html</loc>.*?</url>)", lambda m: m.group(1) + "\n" + nuevas, s, count=1)
    sm.write_text(s, encoding="utf-8")
    print(f"{len(fichas)} fichas")


if __name__ == "__main__":
    main()
