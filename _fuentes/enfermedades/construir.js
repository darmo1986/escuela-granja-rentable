/* Genera enfermedades.html y enfermedades/<id>.html desde articulos.json.
   node _fuentes/enfermedades/construir.js
   No publica nada: solo escribe HTML estático.
   La fuente vive en _fuentes para que GitHub Pages no sirva las notas internas. */
var fs = require("fs");
var path = require("path");

var SRC = __dirname;
var ROOT = path.join(SRC, "..", "..");
var DIR = path.join(ROOT, "enfermedades");
var data = JSON.parse(fs.readFileSync(path.join(SRC, "articulos.json"), "utf8"));
var calc = fs.readFileSync(path.join(ROOT, "calculadora.html"), "utf8");
var SITIO = "https://granjarentable.com";

function slice(html, start, end) {
  var i = html.indexOf(start);
  var j = html.indexOf(end, i);
  if (i < 0 || j < 0) throw new Error("No encuentro " + start);
  return html.slice(i, j + end.length);
}

var CABECERA = slice(calc, '<a class="skip"', "</header>") + '\n<p id="ref-note" class="ref-note" hidden></p>\n';
CABECERA = CABECERA.replace(/<a href="tienda\.html#salud">[\s\S]*?<\/a>\s*/g, "");
CABECERA = CABECERA.replace('<a data-nav="calculadora" aria-current="page"', '<a data-nav="calculadora"');
CABECERA = CABECERA.replace('<a data-nav="enfermedades"', '<a data-nav="enfermedades" aria-current="page"');
var ICONO = calc.match(/<link rel="icon" href="favicon\.ico">/)?.[0] || "";
var ESTILO = calc.match(/<link rel="stylesheet" href="css\/estilo\.css[^"]*">/)?.[0] || '<link rel="stylesheet" href="css/estilo.css">';
var ARRANQUE = calc.match(/<script src="js\/boot\.js[^"]*"><\/script>/)?.[0] || '<script src="js/boot.js"></script>';
var PIE = slice(calc, "<footer", "</footer>") + "\n" + slice(calc, '<a class="wa-float"', "</a>");

function relativize(html, root) {
  if (!root) return html;
  return html.replace(/(\s(?:href|src)=")(?!https?:|mailto:|#|\/\/)([^"]*)/g, function (_, pre, url) {
    return pre + root + url;
  });
}

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function palabras(texto) {
  var t = String(texto || "").trim();
  if (!t) return 0;
  return t.split(/\s+/).length;
}

function textoDe(art) {
  return [
    art.titulo, art.resumen, art.todo,
    (art.reconocer || []).join(" "),
    (art.contagio || []).join(" "),
    (art.prevenir || []).join(" "),
    (art.natural || []).join(" "),
    (art.veterinario || []).join(" ")
  ].join(" ");
}

function minutosDe(art) {
  if (art.minutos) return art.minutos;
  return Math.max(1, Math.round(palabras(textoDe(art)) / 200));
}

function porId(id) {
  var i;
  for (i = 0; i < data.articulos.length; i++) if (data.articulos[i].id === id) return data.articulos[i];
  return null;
}

function catDe(id) {
  var i;
  for (i = 0; i < data.categorias.length; i++) if (data.categorias[i].id === id) return data.categorias[i];
  return null;
}

function etiNombre(id) {
  var i;
  for (i = 0; i < data.etiquetas.length; i++) if (data.etiquetas[i].id === id) return data.etiquetas[i].nombre;
  return id;
}

function sintomasDe(id) {
  return data.sintomas.filter(function (s) { return s.articulos.indexOf(id) !== -1; });
}

function lista(items) {
  if (!items || !items.length) return "";
  return "<ul>\n" + items.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("\n") + "\n</ul>\n";
}

function textoOficial(newcastle) {
  if (newcastle) return 'Avisa de inmediato al servicio oficial de sanidad animal. En <a href="https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/newcastle/enf_newcastle">España</a>, contacta con el servicio veterinario oficial de tu comunidad autónoma. Consulta las vías oficiales en <a href="https://www.gob.mx/senasica/documentos/enfermedad-de-newcastle-velogenico">México, SENASICA</a>, <a href="https://www.ica.gov.co/micrositios/newcastle">Colombia, ICA</a> y <a href="https://www.gob.pe/institucion/senasa/contacto-y-numeros-de-emergencias">Perú, SENASA</a>. No des remedios caseros, no traslades las aves y no esperes a confirmarlo en casa.';
  return 'Avisa de inmediato al servicio oficial de sanidad animal. En <a href="https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/influenza-aviar/influenza_aviar">España</a>, contacta con el servicio veterinario oficial de tu comunidad autónoma. En <a href="https://www.gob.mx/senasica/acciones-y-programas/campana-nacional-para-la-prevencion-control-y-erradicacion-de-la-influenza-aviar-notificable">México, SENASICA</a>. En <a href="https://www.ica.gov.co/noticias/ica-medidas-prevencion-influenza-aviar">Colombia, ICA</a>. En <a href="https://www.gob.pe/institucion/senasa/campa%C3%B1as/18061-influenza-aviar">Perú, SENASA</a>. No des remedios caseros, no muevas las aves a otra granja y no esperes a confirmarlo en casa. Ante un ave enferma, llama al veterinario.';
}

function avisoGripe() {
  return '<aside class="enf-oficial"><p><strong>Declaración obligatoria. Gripe aviar.</strong> La gripe aviar es una zoonosis: puede pasar a las personas. No toques aves enfermas o muertas ni las traslades sin instrucciones. ' + textoOficial() + "</p></aside>\n";
}

function avisoNewcastle() {
  return '<aside class="enf-oficial"><p><strong>Declaración obligatoria. Newcastle.</strong> Puede causar conjuntivitis en las personas que la manipulan. No toques aves enfermas o muertas ni las traslades sin instrucciones. ' + textoOficial(true) + "</p></aside>\n";
}

function avisoOficial(art) {
  if (art && art.id === "newcastle") return avisoNewcastle();
  return avisoGripe();
}

function validar() {
  var ids = {};
  var dosis = /\d+(?:[.,]\d+)?\s*(?:mg|ml|mcg|µg|ui|g\/l|cc)\b/i;
  var farmaco = /\b(?:ivermectina|amoxicilina|enrofloxacina|doxiciclina|toltrazuril|sulfadimidina)\b/i;
  data.articulos.forEach(function (art) {
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(art.id)) throw new Error("id raro " + art.id);
    if (ids[art.id]) throw new Error("id repetido " + art.id);
    ids[art.id] = true;
    if (!catDe(art.categoria)) throw new Error("categoría " + art.categoria);
    if (!art.metaTitulo || !art.metaDescripcion) throw new Error("faltan metas " + art.id);
    if (art.metaDescripcion.length > 170) throw new Error("meta larga " + art.id + " " + art.metaDescripcion.length);
    if (dosis.test(textoDe(art)) || farmaco.test(textoDe(art))) throw new Error("posible dosis o fármaco en " + art.id);
    (art.etiquetas || []).forEach(function (e) {
      if (!data.etiquetas.some(function (x) { return x.id === e; })) throw new Error("etiqueta " + e);
    });
    if (art.declaracion) {
      if ((art.natural || []).length) throw new Error(art.id + " es de declaración y no puede llevar remedios");
      if ((art.etiquetas || []).indexOf("natural") !== -1) throw new Error(art.id + " no lleva la etiqueta natural");
    }
    if (art.estado === "borrador" && !art.todo) throw new Error("falta TODO " + art.id);
    if (art.estado === "completo") {
      ["reconocer", "contagio", "prevenir", "veterinario"].forEach(function (k) {
        if (!art[k] || art[k].length < 2) throw new Error(art.id + " incompleto en " + k);
      });
    }
    if (art.estado === "completo" && !(art.fuentes || []).length) throw new Error("falta una fuente concreta: " + art.id);
    (art.fuentes || []).forEach(function (ref) {
      if (!ref.nombre || !/^https:\/\//.test(ref.url)) throw new Error("fuente inválida " + art.id);
    });
    (art.imagenes || []).forEach(function (img) {
      if (!img.alt) throw new Error("falta alt " + art.id);
      if (img.src || img.url) throw new Error("no se admiten imágenes enlazadas en " + art.id);
    });
    (art.relacionados || []).forEach(function (r) {
      if (!data.articulos.some(function (a) { return a.id === r; })) throw new Error("relacionado " + r);
    });
  });
  data.sintomas.forEach(function (s) {
    s.articulos.forEach(function (id) {
      if (!ids[id]) throw new Error("síntoma " + s.id + " apunta a " + id);
    });
  });
}

function head(opts) {
  var tituloPestana = opts.tabTitle || opts.title;
  var root = opts.root;
  var canon = SITIO + opts.path;
  return '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>' + esc(tituloPestana) + '</title>\n<meta name="description" content="' + esc(opts.description) + '">\n<link rel="canonical" href="' + esc(canon) + '">\n<meta name="robots" content="' + (opts.robots || "index,follow") + '">\n<meta property="og:url" content="' + esc(canon) + '">\n<meta property="og:type" content="' + (opts.article ? "article" : "website") + '">\n<meta property="og:title" content="' + esc(opts.title) + '">\n<meta property="og:description" content="' + esc(opts.description) + '">\n<meta property="og:image" content="' + SITIO + '/img/og-default.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:locale" content="es_419">\n<meta property="og:image:alt" content="Gallinas en un gallinero de Granja Rentable">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="' + esc(opts.title) + '">\n<meta name="twitter:description" content="' + esc(opts.description) + '">\n<meta name="twitter:image" content="' + SITIO + '/img/og-default.jpg">\n<meta name="theme-color" content="#1F5E2E">\n' + (ICONO ? relativize(ICONO, root) + "\n" : "") + '<link rel="icon" href="' + root + 'img/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="' + root + 'img/favicon.png" sizes="64x64" type="image/png">\n' + relativize(ESTILO, root) + '\n' + relativize(ARRANQUE, root) + '\n' + (opts.schema ? '<script type="application/ld+json">\n' + opts.schema + "\n</script>\n" : "") + "</head>\n";
}

function scripts(root, extra) {
  function tag(nombre) {
    var buscar = new RegExp('<script src="js/' + nombre + '\\.js[^"]*"><\\/script>');
    var original = calc.match(buscar)?.[0] || '<script src="js/' + nombre + '.js"></script>';
    return relativize(original, root);
  }
  return ["config", "app", "catalogo", "site"].map(tag).join("\n") + "\n" + (extra || "");
}

function anuncio(tipo) {
  return '<aside class="ad-inline" data-ad-size="' + tipo + '"><p class="ad-label">Publicidad</p><div class="ad-slot" data-ad-slot="' + tipo + '" data-ad-size="' + tipo + '"></div></aside>\n';
}

function pagina(opts) {
  var root = opts.root;
  return head(opts) + '<body data-root="' + root + '">\n' + relativize(CABECERA, root) + '<main id="contenido">\n' + opts.main + anuncio("rect") + "</main>\n" + relativize(PIE, root) + "\n" + scripts(root, opts.extra) + "</body>\n</html>\n";
}

function schemaArticulo(art) {
  var url = SITIO + "/enfermedades/" + art.id + ".html";
  return JSON.stringify({
    "@context": "https://schema.org",
    "@type": "Article",
    headline: art.titulo,
    description: art.metaDescripcion,
    inLanguage: "es",
    datePublished: art.fecha || undefined,
    dateModified: art.actualizado,
    mainEntityOfPage: url,
    author: { "@type": "Organization", name: "Granja Rentable", url: SITIO + "/" },
    publisher: { "@type": "Organization", name: "Granja Rentable", url: SITIO + "/" }
  }, null, 2);
}

var ICONOS = {
  respiratorias: '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M5 16h5l2.2-5 3.2 10 2.4-5H27"/></svg>',
  viricas: '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" d="M16 5 28 27H4z"/><path fill="currentColor" d="M15 13h2v7h-2zm0 9h2v2h-2z"/></svg>',
  parasitarias: '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="4" fill="currentColor"/><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M16 8V4M16 28v-4M8 16H4M28 16h-4M10 10 7 7M22 22l3 3M22 10l3-3M10 22l-3 3"/></svg>',
  digestivas: '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" d="M12 6h6a6 6 0 0 1 0 12h-2a5 5 0 0 0 0 10"/></svg>',
  carencias: '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 5c2 6-2 8-2 13a6 6 0 1 0 8 0c0-5-4-7-2-13-2 3-4 3-4 0z"/></svg>',
  puesta: '<svg viewBox="0 0 32 32" aria-hidden="true"><ellipse cx="16" cy="18" rx="8" ry="10" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>',
  patas: '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M10 26c0-6 2-8 6-8s6 2 6 8M12 14v4M16 12v6M20 14v4"/></svg>',
  pollitos: '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="15" cy="16" r="7" fill="none" stroke="currentColor" stroke-width="2.2"/><path fill="currentColor" d="M21 15h5l-5 3zM13 12.5h2.2V15H13z"/></svg>'
};

function menuDe(cat) {
  return cat.menu || cat.nombre;
}

function publicados() {
  return data.articulos.filter(function (a) { return a.estado === "completo"; });
}
function deCategoria(id) {
  return data.articulos.filter(function (a) { return a.categoria === id; });
}

function textoCuenta(id) {
  var listas = deCategoria(id).filter(function (a) { return a.estado === "completo"; }).length;
  if (!listas) return "Sin fichas publicadas";
  return listas === 1 ? "1 ficha publicada" : listas + " fichas publicadas";
}

function migas(items) {
  return '<nav class="enf-migas" aria-label="Ruta"><ol>\n' + items.map(function (item, i) {
    var ultimo = i === items.length - 1;
    if (ultimo || !item.href) return '<li aria-current="page">' + esc(item.texto) + "</li>";
    return '<li><a href="' + esc(item.href) + '">' + esc(item.texto) + "</a></li>";
  }).join("\n") + "\n</ol></nav>\n";
}

function subnav(activo, prefijo) {
  var enlaces = data.categorias.map(function (cat) {
    var n = deCategoria(cat.id).filter(function (a) { return a.estado === "completo"; }).length;
    var inner = "<span>" + esc(menuDe(cat)) + '</span><span class="enf-sub-n">' + n + "</span>";
    if (!n) return '<li><span class="enf-sub-off">' + inner + "</span></li>";
    var actual = cat.id === activo ? ' aria-current="page"' : "";
    return '<li><a href="' + esc(prefijo + cat.id) + '.html"' + actual + ">" + inner + "</a></li>";
  }).join("\n");
  return '<details class="enf-sub" open>\n<summary>Categorías</summary>\n<ul class="enf-sub-lista">\n' + enlaces + "\n</ul>\n</details>\n";
}

function zona(activo, prefijo, cuerpo) {
  return '<div class="enf-zona">\n' + subnav(activo, prefijo) + '<div class="enf-zona-main">\n' + cuerpo + "</div>\n</div>\n";
}

function vecinos(art) {
  var lista = deCategoria(art.categoria).filter(function (a) { return a.estado === "completo"; });
  var i = 0;
  for (; i < lista.length; i++) if (lista[i].id === art.id) break;
  var prev = lista[i - 1];
  var next = lista[i + 1];
  if (!prev && !next) return "";
  function lado(otro, rel, etiqueta) {
    if (!otro) return "<span></span>";
    var extra = otro.estado === "borrador" ? " · próximamente" : "";
    return '<a rel="' + rel + '" href="' + esc(otro.id) + '.html"><span class="fine">' + etiqueta + '</span><strong>' + esc(otro.titulo) + extra + "</strong></a>";
  }
  return '<nav class="enf-vecinos" aria-label="Fichas de esta categoría">\n' + lado(prev, "prev", "Anterior") + "\n" + lado(next, "next", "Siguiente") + "\n</nav>\n";
}

function ficha(art) {
  var root = "../";
  var cat = catDe(art.categoria);
  var mins = minutosDe(art);
  var tags = (art.etiquetas || []).map(function (e) { return '<li>' + esc(etiNombre(e)) + "</li>"; }).join("");
  var rel = (art.relacionados || []).map(function (id) {
    var otro = porId(id);
    if (!otro || otro.estado !== "completo") return "";
    return '<li><a href="' + esc(id) + '.html">' + esc(otro.titulo) + "</a></li>";
  }).join("");
  if (art.estado !== "completo") {
    var corto = "<h1>" + esc(art.titulo) + "</h1>\n" +
      '<p class="enf-aviso">' + esc(data.aviso) + "</p>\n" +
      (art.declaracion ? avisoOficial(art) : "") +
      "<p>Esta ficha todavía no está publicada.</p>\n";
    var mainCorto = migas([
      { href: root + "index.html", texto: "Inicio" },
      { href: root + "enfermedades.html", texto: "Enfermedades" },
      { href: "categoria/" + cat.id + ".html", texto: menuDe(cat) },
      { texto: art.titulo }
    ]) + zona(cat.id, "categoria/", corto);
    return pagina({
      root: root,
      path: "/enfermedades/" + art.id + ".html",
      title: art.titulo + " | Enfermedades | Granja Rentable",
      description: "Ficha en preparación. Todavía no está publicada.",
      robots: "noindex,follow",
      main: mainCorto,
      extra: '<script src="' + root + 'js/enfermedades.js"></script>\n'
    });
  }
  var cuerpo = "";
  cuerpo += "<h1>" + esc(art.tituloPagina || art.titulo) + "</h1>\n";
  cuerpo += '<p class="enf-aviso">' + esc(data.aviso) + "</p>\n";
  if (art.declaracion) cuerpo += avisoOficial(art);
  cuerpo += "<p>" + esc(art.resumen) + "</p>\n";
  cuerpo += '<p class="enf-meta">Lectura: ' + mins + ' min · Revisión editorial: <time datetime="' + esc(art.actualizado) + '">' + esc(art.actualizado) + '</time></p>\n';
  cuerpo += art.fecha
    ? '<p class="enf-meta">Publicación original documentada: <time datetime="' + esc(art.fecha) + '">' + esc(art.fecha) + '</time></p>\n'
    : '<p class="enf-meta">No consta una fecha verificable de primera publicación de la ficha completa.</p>\n';
  if (tags) cuerpo += '<ul class="badges">' + tags + "</ul>\n";
  cuerpo += anuncio("banner");
  cuerpo += '<article class="enf-lectura">\n';
  cuerpo += "<h2>Cómo reconocerla</h2>\n" + lista(art.reconocer);
  var tituloContexto = ["digestivas", "pollitos", "carencias", "huevo-retenido", "prolapso", "pododermatitis"].includes(art.id) ? "Causas y factores de riesgo" : "Cómo se contagia";
  cuerpo += "<h2>" + tituloContexto + "</h2>\n" + lista(art.contagio);
  cuerpo += "<h2>Cómo prevenirla</h2>\n" + lista(art.prevenir);
  if (art.declaracion) {
    cuerpo += "<h2>Sin remedios caseros</h2>\n" + avisoOficial(art);
    cuerpo += "<p>Esta ficha no trae soluciones naturales ni tratamientos de casa. En una enfermedad de declaración obligatoria eso se omite a propósito.</p>\n";
  } else if ((art.natural || []).length) {
    cuerpo += '<h2>Cuidados de apoyo</h2>\n<aside class="enf-natural"><p><strong>Apoyo, no una cura.</strong> Lo de abajo no sustituye al veterinario y no promete curar.</p></aside>\n' + lista(art.natural);
  }
  cuerpo += "<h2>Cuándo ir al veterinario</h2>\n" + lista(art.veterinario);
  if ((art.fuentes || []).length) {
    cuerpo += '<h2>Fuentes de consulta</h2>\n<ul>\n' + art.fuentes.map(function (ref) {
      return '<li><a href="' + esc(ref.url) + '">' + esc(ref.nombre) + '</a></li>';
    }).join("\n") + '</ul>\n';
  }
  if (art.id === "acaro-rojo") cuerpo += '<h2 id="piojos">Piojos</h2><p>No son lo mismo que el ácaro rojo. Consulta la <a href="piojos.html">ficha de piojos</a> para distinguirlos.</p>\n';
  if ((art.recursos || []).length) {
    cuerpo += '<h2>Recursos relacionados</h2><ul>' + art.recursos.map(function (ref) {
      return '<li><a href="' + esc(ref.url) + '">' + esc(ref.nombre) + '</a></li>';
    }).join("") + "</ul>\n";
  }
  if ((art.apartadoPiojos || []).length) {
    cuerpo += '<h2 id="piojos">Piojos</h2>\n' + art.apartadoPiojos.map(function (p) {
      return '<p>' + (p.titulo ? '<strong>' + esc(p.titulo) + '</strong> ' : '') + esc(p.texto) + '</p>\n';
    }).join('');
  }
  if (rel) cuerpo += "<h2>Fichas relacionadas</h2>\n<ul>\n" + rel + "</ul>\n";
  cuerpo += vecinos(art);
  cuerpo += '<aside class="enf-cta panel">\n<h2>Seguir aprendiendo</h2>\n<p>El curso gratis recorre el manejo del gallinero. El canal de YouTube es @GranjaRentable. Ninguno de los dos sustituye al veterinario.</p>\n<p class="enf-cta-acciones"><a class="btn gold" href="' + root + 'curso.html">Ir al curso</a> <a class="btn sec" href="https://www.youtube.com/@GranjaRentable">Ver el canal</a></p>\n</aside>\n';
  cuerpo += '<p class="enf-aviso">' + esc(data.aviso) + "</p>\n";
  cuerpo += "</article>\n";
  var main = migas([
    { href: root + "index.html", texto: "Inicio" },
    { href: root + "enfermedades.html", texto: "Enfermedades" },
    { href: "categoria/" + cat.id + ".html", texto: menuDe(cat) },
    { texto: art.titulo }
  ]) + zona(cat.id, "categoria/", cuerpo);
  return pagina({
    root: root,
    path: "/enfermedades/" + art.id + ".html",
    title: art.metaTitulo,
    tabTitle: art.tituloPestana,
    description: art.metaDescripcion,
    article: true,
    schema: schemaArticulo(art),
    main: main,
    extra: '<script src="' + root + 'js/enfermedades.js"></script>\n'
  });
}

function tarjeta(art, href) {
  var cat = catDe(art.categoria);
  var sints = sintomasDe(art.id);
  var busca = [
    art.titulo, art.estado === "completo" ? art.resumen : "", cat.nombre, menuDe(cat),
    (art.etiquetas || []).map(etiNombre).join(" "),
    sints.map(function (s) { return s.texto; }).join(" ")
  ].join(" ");
  var tags = (art.etiquetas || []).map(function (e) { return '<li>' + esc(etiNombre(e)) + "</li>"; }).join("");
  var estado = art.estado === "borrador" ? " · Próximamente" : "";
  var obliga = art.declaracion ? " · Declaración obligatoria" : "";
  return '<article class="enf-card panel" data-enf="' + esc(art.id) + '" data-categoria="' + esc(art.categoria) + '" data-etiquetas="' + esc((art.etiquetas || []).join(" ")) + '" data-sintomas="' + esc(sints.map(function (s) { return s.id; }).join(" ")) + '" data-busca="' + esc(busca) + '">\n' +
    '<p class="enf-meta">' + esc(menuDe(cat)) + " · " + minutosDe(art) + " min" + estado + obliga + "</p>\n" +
    "<h3>" + (art.estado === "completo" ? "<a href=\"" + esc(href) + "\">" + esc(art.titulo) + "</a>" : esc(art.titulo)) + "</h3>\n" +
    "<p>" + (art.estado === "completo" ? esc(art.resumen) : "Se publicará cuando esté revisada.") + "</p>\n" +
    (tags ? '<ul class="badges">' + tags + "</ul>\n" : "") +
    "</article>\n";
}

function indice() {
  var sintomas = data.sintomas.map(function (s) {
    return '<button type="button" class="btn sec" data-sintoma="' + esc(s.id) + '"' + (s.oficial ? ' data-oficial="1"' : "") + ">" + esc(s.texto) + "</button>";
  }).join("\n");
  var etiquetas = data.etiquetas.map(function (e) {
    return '<button type="button" class="btn sec" data-etiqueta="' + esc(e.id) + '">' + esc(e.nombre) + "</button>";
  }).join("\n");
  var resultados = publicados().map(function (art) {
    return tarjeta(art, "enfermedades/" + art.id + ".html");
  }).join("");
  var cats = data.categorias.map(function (cat) {
    var n = deCategoria(cat.id).filter(function (a) { return a.estado === "completo"; }).length;
    var inner = '<span class="enf-cat-ico">' + ICONOS[cat.id] + '</span><span><strong>' + esc(menuDe(cat)) + '</strong><span class="fine">' + esc(textoCuenta(cat.id)) + "</span></span>";
    if (!n) return '<div class="enf-cat" data-cat="' + esc(cat.id) + '">' + inner + "</div>";
    return '<a class="enf-cat" data-cat="' + esc(cat.id) + '" href="enfermedades/categoria/' + esc(cat.id) + '.html">' + inner + "</a>";
  }).join("\n");
  var schema = JSON.stringify({
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "Enfermedades de gallinas y pollos",
    description: "Zona para reconocer problemas frecuentes de gallinas y pollitos. No sustituye al veterinario.",
    inLanguage: "es",
    url: SITIO + "/enfermedades.html",
    isPartOf: { "@type": "WebSite", name: "Granja Rentable", url: SITIO + "/" }
  }, null, 2);
  var cuerpo = "";
  cuerpo += '<section class="panel enf-buscador" aria-labelledby="enf-que">\n<h2 id="enf-que">¿Qué le pasa a mi gallina?</h2>\n<p>Elige un signo o escribe una palabra. Salen las fichas que más se acercan. No es un diagnóstico.</p>\n<div class="enf-filtros" id="enf-sintomas">\n' + sintomas + '\n</div>\n<p id="enf-oficial" class="enf-oficial" hidden>Si ves muertes repentinas o muchas aves enfermas a la vez, avisa de inmediato a sanidad animal. No es un caso para remedios de casa. Las fichas de gripe aviar y Newcastle lo explican.</p>\n<label class="enf-label" for="enf-buscar">Buscar</label>\n<input id="enf-buscar" class="enf-buscar" type="search" placeholder="Cara hinchada, ácaro, pollito…" autocomplete="off">\n<div class="enf-filtros" id="enf-etiquetas">\n' + etiquetas + '\n</div>\n<p><button type="button" class="btn sec" id="enf-limpiar">Limpiar búsqueda</button> <span id="enf-cuenta" class="fine"></span></p>\n</section>\n';
  cuerpo += '<div id="enf-resultados" class="enf-grid" hidden>\n' + resultados + "</div>\n";
  cuerpo += "<h2>Las ocho categorías</h2>\n<p class=\"fine\">Hay " + publicados().length + " fichas orientativas. Elige un signo o una categoría para encontrar la que necesitas.</p>\n";
  cuerpo += '<div class="enf-cats">\n' + cats + "\n</div>\n";
  var main = migas([
    { href: "index.html", texto: "Inicio" },
    { texto: "Enfermedades" }
  ]);
  main += '<header class="page-hero">\n<p class="kicker">Zona de enfermedades</p>\n<h1>Enfermedades de gallinas y pollos</h1>\n<p>Empieza por el signo que ves y, si prefieres, entra por una categoría. Ante un ave enferma, llama al veterinario.</p>\n<p class="enf-aviso">' + esc(data.aviso) + "</p>\n</header>\n";
  main += zona("", "enfermedades/categoria/", cuerpo);
  return pagina({
    root: "",
    path: "/enfermedades.html",
    title: "Enfermedades de gallinas y pollos | Granja Rentable",
    description: "Zona orientativa de enfermedades de gallinas y pollitos. Busca por síntoma o entra en una de las ocho categorías. Sin dosis.",
    schema: schema,
    main: main,
    extra: '<script src="js/enfermedades.js"></script>\n'
  });
}

function paginaCategoria(cat) {
  var lista = deCategoria(cat.id);
  var listas = lista.filter(function (a) { return a.estado === "completo"; });
  var cuerpo = "";
  cuerpo += "<h1>" + esc(cat.nombre) + "</h1>\n";
  cuerpo += "<p>" + esc(cat.nota) + "</p>\n";
  cuerpo += '<p class="enf-aviso">' + esc(data.aviso) + "</p>\n";
  if (cat.id === "viricas") {
    cuerpo += '<h2>Fichas por enfermedad vírica</h2><ul>'
      + '<li><a href="../gripe-aviar.html">Gripe aviar</a></li>'
      + '<li><a href="../newcastle.html">Newcastle</a></li>'
      + '<li><a href="../marek.html">Marek</a></li>'
      + '<li><a href="../bronquitis.html">Bronquitis infecciosa aviar</a></li>'
      + '</ul><p>Estas fichas orientan sobre prevención y cuándo avisar a un veterinario. No incluyen pautas de tratamiento ni dosis.</p>\n';
    cuerpo += avisoGripe() + avisoNewcastle();
  }
  if (!listas.length) cuerpo += "<p>Todavía no hay fichas publicadas en esta categoría.</p>\n";
  else cuerpo += '<div class="enf-grid">\n' + listas.map(function (art) {
    return tarjeta(art, "../" + art.id + ".html");
  }).join("") + "</div>\n";
  var main = migas([
    { href: "../../index.html", texto: "Inicio" },
    { href: "../../enfermedades.html", texto: "Enfermedades" },
    { texto: menuDe(cat) }
  ]) + zona(cat.id, "", cuerpo);
  return pagina({
    root: "../../",
    path: "/enfermedades/categoria/" + cat.id + ".html",
    title: menuDe(cat) + " | Enfermedades | Granja Rentable",
    description: menuDe(cat) + ": " + (listas.length ? listas.length + (listas.length === 1 ? " ficha redactada" : " fichas redactadas") : "fichas próximamente") + ". Información orientativa, sin dosis.",
    schema: JSON.stringify({
      "@context": "https://schema.org",
      "@type": "CollectionPage",
      name: cat.nombre,
      description: cat.nota,
      inLanguage: "es",
      url: SITIO + "/enfermedades/categoria/" + cat.id + ".html",
      isPartOf: { "@type": "WebSite", name: "Granja Rentable", url: SITIO + "/" }
    }, null, 2),
    robots: "noindex,follow",
    main: main,
    extra: '<script src="../../js/enfermedades.js"></script>\n'
  });
}

function sitemap() {
  var file = path.join(ROOT, "sitemap.xml");
  var xml = fs.readFileSync(file, "utf8");
  data.articulos.filter(function (a) { return a.estado !== "completo"; }).forEach(function (a) {
    var loc = SITIO + "/enfermedades/" + a.id + ".html";
    xml = xml.replace(/\s*<url>\s*<loc>([^<]*)<\/loc>[\s\S]*?<\/url>/g, function (bloque, actual) {
      return actual === loc ? "" : bloque;
    });
  });
  var destinos = [SITIO + "/enfermedades.html"].concat(publicados().map(function (a) {
    return SITIO + "/enfermedades/" + a.id + ".html";
  }));
  var nuevas = destinos.filter(function (loc) { return xml.indexOf("<loc>" + loc + "</loc>") === -1; });
  if (nuevas.length) {
    xml = xml.replace("</urlset>", nuevas.map(function (loc) { return "<url><loc>" + loc + "</loc></url>"; }).join("\n") + "\n</urlset>");
  }
  fs.writeFileSync(file, xml);
}

// Retira únicamente comentarios editoriales de trabajo, no los marcadores del menú y pie.
function sinPendientesEditoriales(html) {
  return html.replace(/<!--(?:(?!-->)[\s\S])*?-->/g, function (comentario) {
    return /\b(?:TODO|FIXME|pendiente|notaEditorial|marcador editorial)\b/i.test(comentario) ? "" : comentario;
  });
}

validar();
// Un HTML con contenido real no debe volver a un stub fuera de una retirada deliberada.
data.articulos.forEach(function (art) {
  if (art.estado === "completo") return;
  var destino = path.join(DIR, art.id + ".html");
  var previo = fs.existsSync(destino) ? fs.readFileSync(destino, "utf8") : "";
  if (/<article class="enf-lectura"|<h2[^>]*>\s*(?:Qué (?:es|son)|Síntomas: cómo detectarla|Cómo reconocerla)/i.test(previo)) {
    throw new Error("Se ha protegido el contenido de " + art.id + ": completa su ficha de origen antes de regenerar");
  }
});
fs.mkdirSync(path.join(DIR, "categoria"), { recursive: true });
fs.writeFileSync(path.join(ROOT, "enfermedades.html"), sinPendientesEditoriales(indice()));
data.categorias.forEach(function (cat) {
  fs.writeFileSync(path.join(DIR, "categoria", cat.id + ".html"), sinPendientesEditoriales(paginaCategoria(cat)));
});
data.articulos.forEach(function (art) {
  fs.writeFileSync(path.join(DIR, art.id + ".html"), sinPendientesEditoriales(ficha(art)));
});
if (!fs.existsSync(path.join(DIR, "index.html"))) fs.writeFileSync(path.join(DIR, "index.html"), '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>Enfermedades de gallinas y pollos | Granja Rentable</title>\n<link rel="canonical" href="https://granjarentable.com/enfermedades.html">\n<meta name="robots" content="noindex">\n<meta http-equiv="refresh" content="0; url=../enfermedades.html">\n<script>location.replace("../enfermedades.html"+location.search+location.hash);</script>\n</head>\n<body>\n<p><a href="../enfermedades.html">Enfermedades de gallinas y pollos</a></p>\n</body>\n</html>\n');
sitemap();
console.log("fichas", data.articulos.length);
data.articulos.forEach(function (a) {
  console.log((a.estado === "completo" ? "OK " : "TODO ") + a.id + " " + minutosDe(a) + " min");
});
