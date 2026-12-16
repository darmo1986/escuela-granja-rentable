/* Genera enfermedades.html y enfermedades/<id>.html desde articulos.json.
   node _fuentes/enfermedades/construir.js
   No publica nada: escribe HTML estático y las entradas de salud del sitemap local.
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
CABECERA = CABECERA.replace(/ aria-current="page"/g, "");
CABECERA = CABECERA.replace('<a data-nav="enfermedades"', '<a data-nav="enfermedades" aria-current="page"');
var ICONO = calc.match(/<link rel="icon" href="favicon\.ico">/)?.[0] || "";
// Conserva la versión que usan las páginas de Enfermedades tras la actualización de desplegables.
var ESTILO = '<link rel="stylesheet" href="css/estilo.css?v=20261215-desplegables">';
var ARRANQUE = calc.match(/<script src="js\/boot\.js[^"]*"><\/script>/)?.[0] || '<script src="js/boot.js"></script>';
var PIE = slice(calc, "<footer", "</footer>") + "\n" + slice(calc, '<a class="wa-float"', "</a>");

function relativize(html, root) {
  if (!root) return html;
  return html.replace(/(\s(?:href|src)=")(?!https?:|mailto:|#|\/)([^"]*)/g, function (_, pre, url) {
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
    art.titulo, art.resumen, art.alcance, art.urgencia, art.personas, art.detallePersonas, art.nivelOficial.texto,
    (art.reconocer || []).join(" "),
    (art.contagio || []).join(" "),
    (art.prevenir || []).join(" "),
    (art.cuidadosDeApoyo || []).join(" "),
    (art.veterinario || []).join(" "),
    (art.registro || []).join(" ")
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

function rutasParaAvisar() {
  return '<p><strong>Dónde avisar:</strong> en España, contacta con el <a href="https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/directorio_ccaa_sanidad_animal">servicio veterinario oficial de tu comunidad autónoma (directorio MAPA)</a>. En Colombia, contacta con tu <a href="https://www.ica.gov.co/atencion-al-ciudadano/canales-de-atencion">oficina del ICA</a>. En otros países, llama al servicio veterinario oficial de tu localidad. Canales oficiales consultados el <time datetime="2026-12-16">16 de diciembre de 2026</time>.</p>';
}

function avisoBreve(root) {
  return '<aside class="enf-oficial" aria-label="Aviso urgente"><strong>Si hay muertes repentinas o varias aves enferman de golpe,</strong> avisa de inmediato al servicio oficial de sanidad animal, sea cual sea la especie. No toques aves enfermas ni cadáveres. No muevas aves, huevos, cama ni material. <a href="' + root + 'enfermedades.html#aviso-urgente">Dónde avisar</a>.</aside>\n';
}

function alcance(art) {
  return '<p class="enf-alcance"><strong>' + esc(data.poblaciones[art.poblacion]) + '</strong></p>\n';
}

function orientacionPorEspecie() {
  return `<section class="panel" id="especies" aria-labelledby="enf-especies">
<h2 id="enf-especies">¿Qué aves tienes y para qué las crías?</h2>
<p>Describe cada grupo por separado al veterinario. Indica la especie, la edad, el destino del lote y qué ha cambiado desde el último recuento. Si hay una urgencia, llama antes de completar esos datos.</p>
<h3 id="engorde">Pollos de engorde · carne</h3>
<p>Observa desde fuera del corral si alguno ha dejado de caminar con el grupo o tiene dificultades para llegar al agua. Anota en qué zona ocurre y si la cama está húmeda o compactada. Una cojera puede tener distintas causas. No la atribuyas a una lesión concreta solo por la forma de caminar.</p>
<p>La <a href="https://www.efsa.europa.eu/es/plain-language-summary/welfare-broilers-farm">EFSA, en su evaluación de los pollos de engorde</a>, relaciona la movilidad y las lesiones de las patas con las condiciones del alojamiento. Para aves jóvenes consulta también las fichas de <a href="enfermedades/categoria/pollitos.html">cría de pollitos de gallina</a>.</p>
<h3 id="ponedoras">Gallinas ponedoras · huevos</h3>
<p>Registra cuántas gallinas había y cuántos huevos recogiste, incluidos los descartes. Apunta aparte las heridas visibles y los cambios de plumaje que describe la <a href="https://www.efsa.europa.eu/en/efsajournal/pub/7789">EFSA para ponedoras</a>. Una caída de producción en el lote y una gallina que puja repetidamente son observaciones diferentes. Esta última necesita atención veterinaria urgente.</p>
<p>Consulta los <a href="enfermedades/categoria/puesta.html">problemas individuales de puesta</a>. Si el aviso se refiere a huevos de consumo, revisa la <a href="enfermedades/salmonela-ponedoras.html">trazabilidad de la partida</a>.</p>
<h3 id="codornices">Codorniz japonesa · puesta, engorde o reproducción</h3>
<p>La <a href="https://www.efsa.europa.eu/en/plain-language-summary/welfare-quail-farm">evaluación de la EFSA para la codorniz japonesa</a> (<i>Coturnix japonica</i>) distingue esos tres destinos. En puesta registra por separado los huevos recogidos y los descartes. En engorde anota la edad del grupo y los cambios de movilidad. En reproductoras identifica el lote de origen de cada tanda de huevos fértiles.</p>
<p><strong>¿Hubo saltos y golpes contra el techo?</strong> Indica si observaste lesiones tras un sobresalto y en qué recinto sucedió. Revisa la seguridad del alojamiento. La <a href="https://www.efsa.europa.eu/sites/default/files/2023-05/welfare-farmed-ducks-geese-quail-EN.pdf#page=1">infografía de la EFSA, apartado sobre la codorniz japonesa (PDF)</a>, explica por qué importa la altura libre.</p>
<p><strong>¿Qué significa «enfermedad de la codorniz»?</strong> Es otro nombre de la enteritis ulcerativa. El <a href="https://www.msdvetmanual.com/es/aves-de-corral/enteritis-ulcerativa/enteritis-ulcerativa-en-aves-de-producci%C3%B3n">Manual veterinario MSD</a> distingue al colín de Virginia (<i>Colinus virginianus</i>) de las codornices del género <i>Coturnix</i>, en las que otras infecciones pueden causar signos parecidos. No traslades a la japonesa las cifras de mortalidad del colín ni las de un pollo. Si notas diarrea y decaimiento, llama al veterinario. Ante una muerte repentina, avisa también al servicio oficial de inmediato.</p>
<p>Consulta la guía de <a href="blog/codornices-senales-enfermedad.html">señales de alarma en codornices</a> o la de <a href="blog/codornices-alojamiento-seguro.html">alojamiento seguro</a>.</p>
<p class="fine">Revisión documental de este apartado el <time datetime="2026-12-16">16 de diciembre de 2026</time>. Juan es creador educativo de avicultura. No es veterinario ni avicultor en activo. Este contenido está pendiente de revisión veterinaria.</p>
</section>\n`;
}

function avisoUrgente(root) {
  return '<aside class="enf-oficial" aria-label="Aviso urgente"><p><strong>Muertes repentinas o varias aves enfermas de golpe:</strong> avisa de inmediato al servicio oficial de sanidad animal, sea cual sea la especie. No toques aves enfermas ni cadáveres. No muevas aves, huevos, cama ni material. No esperes a identificar la causa en esta web.</p>'
    + rutasParaAvisar()
    + '<p><a href="https://www.woah.org/app/uploads/2023/09/es-hpai-poster-farmers.pdf#page=1">OMSA · Señales de alerta y notificación en aves de corral (PDF)</a></p>'
    + '<p><strong>Para leer:</strong> <a href="' + root + 'enfermedades/gripe-aviar.html">Gripe aviar</a> y <a href="' + root + 'enfermedades/newcastle.html">Newcastle</a>.</p></aside>\n';
}

function avisoOficial(art) {
  var nombre = art.id === "gripe-aviar" ? "gripe aviar" : art.titulo;
  return '<aside class="enf-oficial" aria-label="Aviso urgente"><p><strong>Aviso oficial inmediato ante sospecha de '
    + esc(nombre)
    + '.</strong> Avisa de inmediato al servicio oficial de sanidad animal. No toques aves enfermas ni cadáveres, ni muevas aves, huevos, cama o material. No esperes a confirmarlo en casa.</p>'
    + rutasParaAvisar() + "</aside>\n";
}

const validar = require("./validar.js");

function head(opts) {
  var tituloPestana = opts.tabTitle || opts.title;
  var root = opts.root;
  var canon = SITIO + opts.path;
  return '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>' + esc(tituloPestana) + '</title>\n<meta name="description" content="' + esc(opts.description) + '">\n<link rel="canonical" href="' + esc(canon) + '">\n<meta name="robots" content="' + (opts.robots || "index,follow") + '">\n<meta property="og:url" content="' + esc(canon) + '">\n<meta property="og:type" content="' + (opts.article ? "article" : "website") + '">\n<meta property="og:title" content="' + esc(opts.title) + '">\n<meta property="og:description" content="' + esc(opts.description) + '">\n<meta property="og:image" content="' + SITIO + '/img/og-default.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:locale" content="es_419">\n<meta property="og:image:alt" content="Gallinas en un gallinero de Granja Rentable">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="' + esc(opts.title) + '">\n<meta name="twitter:description" content="' + esc(opts.description) + '">\n<meta name="twitter:image" content="' + SITIO + '/img/og-default.jpg">\n<meta name="theme-color" content="#1F5E2E">\n' + (ICONO ? relativize(ICONO, root) + "\n" : "") + '<link rel="icon" href="' + root + 'img/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="' + root + 'img/favicon.png" sizes="64x64" type="image/png">\n' + relativize(ESTILO, root) + '<link rel="stylesheet" href="' + root + 'css/fichas-salud.css?v=20261216">' + '\n' + relativize(ARRANQUE, root) + '\n' + (opts.schema ? '<script type="application/ld+json">\n' + opts.schema + "\n</script>\n" : "") + ((opts.path === "/enfermedades.html" || opts.path.startsWith("/enfermedades/bienestar-")) ? '<noscript><style>header.top{position:static}</style></noscript>\n' : "") + "</head>\n";
}

function scripts(root, extra) {
  function tag(nombre) {
    var buscar = new RegExp('<script src="js/' + nombre + '\\.js[^"]*"><\\/script>');
    var original = calc.match(buscar)?.[0] || '<script src="js/' + nombre + '.js"></script>';
    return relativize(original, root);
  }
  return ["config", "app", "catalogo", "site"].map(tag).join("\n") + "\n" + (extra || "");
}

function pagina(opts) {
  var root = opts.root;
  if ((opts.tabTitle || opts.title).length > 60 || opts.title.length > 60 || opts.description.length > 150) throw new Error("Metadatos fuera de límites " + opts.path);
  return head(opts) + '<body data-root="' + root + '">\n' + relativize(CABECERA, root) + '<main id="contenido">\n' + opts.main + "</main>\n" + relativize(PIE, root) + "\n" + scripts(root, opts.extra) + "</body>\n</html>\n";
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
  // El estado editorial controla navegación; nunca permite indexación clínica.
  return data.articulos.filter(a => a.estado === "publicada" || a.decisionSEO === "B");
}
function publicadasDeCategoria(id) {
  return publicados().filter(function (a) { return a.categoria === id; });
}

function textoCuenta(id) {
  var listas = publicadasDeCategoria(id).length;
  if (!listas) return "Sin fichas orientativas";
  return listas === 1 ? "1 ficha orientativa" : listas + " fichas orientativas";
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
    var n = publicadasDeCategoria(cat.id).length;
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
  var lista = publicadasDeCategoria(art.categoria);
  var i = 0;
  for (; i < lista.length; i++) if (lista[i].id === art.id) break;
  var prev = lista[i - 1];
  var next = lista[i + 1];
  if (!prev && !next) return "";
  function lado(otro, rel, etiqueta) {
    if (!otro) return "<span></span>";
    var extra = otro.estado === "borrador" ? " · en revisión" : "";
    return '<a rel="' + rel + '" href="' + esc(otro.id) + '.html"><span class="fine">' + etiqueta + '</span><strong>' + esc(otro.titulo) + extra + "</strong></a>";
  }
  return '<nav class="enf-vecinos" aria-label="Fichas de esta categoría">\n' + lado(prev, "prev", "Anterior") + "\n" + lado(next, "next", "Siguiente") + "\n</nav>\n";
}

const EMERGENCIA = "No toques aves enfermas ni cadáveres, no limpies ni desinfectes por tu cuenta, no saques aves, huevos, cama, pienso ni material, y limita quién entra. Llama por teléfono a sanidad animal y al veterinario con la ubicación, la fecha de inicio y un recuento aproximado, y sigue sus instrucciones.";
const PASOS = ["Mira el lote entero antes de tocar un ave: cuántas están afectadas, desde cuándo, si comen y beben, cómo va la puesta y si hay bajas. ", "Anótalo con fecha; ese registro vale más que una foto suelta. ", "Si hay que apartar un ave, hazlo a un sitio seco, tranquilo y con agua y pienso al alcance, con útiles propios, y atiende primero a las sanas. ", "No compartas bebederos, cajas ni calzado entre corrales, y no metas aves nuevas mientras dure el problema. ", "No mediques, no fuerces líquidos por el pico y no manipules lesiones para averiguar qué son. ", "Llama al veterinario con el registro delante y pregunta antes de trasladar aves o recoger muestras."];
const SEGURIDAD = "No consumas ni vendas huevos o carne de aves enfermas o medicadas sin indicación veterinaria y sin cumplir la normativa local; esta web no da tiempos de espera ni reglas de venta. Los cadáveres se gestionan según la autoridad local: no los compostes, entierres ni quemes siguiendo una receta de internet, y si hay sospecha de enfermedad de aviso oficial no los toques ni los muevas hasta que sanidad animal te lo diga.";
const FUENTES = "Fuentes técnicas para contrastar lo que dice esta ficha. Algunas incluyen tratamientos, productos o pautas de su país y su época: no los sigas sin veterinario y sin la etiqueta legal local. Cada fuente dice qué respalda y cuándo se consultó.";
const ALARMA = "Primero la alarma: si varias aves enferman o mueren de golpe, si hay dificultad para respirar, crestas o caras hinchadas o amoratadas, cuellos torcidos, falta de coordinación o una caída brusca de la puesta en todo el lote, no sigas buscando fichas. Avisa a sanidad animal y al veterinario, y no muevas aves, huevos, cama ni material.";

function ficha(art) {
  var root = "../";
  var cat = catDe(art.categoria);
  var mins = minutosDe(art);
  var tags = (art.etiquetas || []).map(function (e) { return '<li>' + esc(etiNombre(e)) + "</li>"; }).join("");
  var rel = (art.relacionados || []).map(function (id) {
    var otro = porId(id);
    if (!otro || otro.estado !== "publicada") return "";
    return '<li><a href="' + esc(id) + '.html">' + esc(otro.titulo) + "</a></li>";
  }).join("");
  var cuerpo = "";
  cuerpo += "<h1>" + esc(art.tituloPagina || art.titulo) + "</h1>\n";
  const inmediato = art.nivelOficial.nivel === "inmediato";
  cuerpo += inmediato ? avisoOficial(art) : avisoBreve(root);
  cuerpo += '<p class="fine"><strong>Ficha en revisión editorial.</strong> Pendiente de revisión veterinaria real. No se presenta como información clínica aprobada.</p>';
  const resumen = [["Especie y alcance", art.alcance], ["Urgencia", art.urgencia],
    ["Aviso oficial", art.nivelOficial.texto], ["Personas", art.personas]];
  cuerpo += '<table class="enf-resumen"><caption>Antes de actuar</caption><tbody>' +
    resumen.map(([k,v]) => '<tr><th scope="row">' + esc(k) + '</th><td>' + esc(v) + '</td></tr>').join("") + '</tbody></table>\n';
  cuerpo += '<p class="fine">' + esc(art.nivelOficial.fuente) + '</p>';
  if (art.detallePersonas) cuerpo += '<p>' + esc(art.detallePersonas) + '</p>';
  cuerpo += '<p class="enf-aviso">' + esc(data.aviso) + '</p>';
  cuerpo += "<p>" + esc(art.resumen) + "</p>\n";
  cuerpo += '<p class="enf-meta">Lectura de ' + mins + ' min · Revisión editorial del <time datetime="' + esc(art.actualizado) + '">' + esc(art.actualizado) + '</time></p>\n';
  if (art.fecha) cuerpo += '<p class="enf-meta">Publicación original documentada el <time datetime="' + esc(art.fecha) + '">' + esc(art.fecha) + '</time></p>\n';
  if (tags) cuerpo += '<ul class="badges">' + tags + "</ul>\n";
  cuerpo += '<article class="enf-lectura">\n<h2>Primeros pasos seguros</h2>\n';
  cuerpo += '<p class="enf-alerta"><strong>Ante una alarma o bajas repentinas</strong> · ' + esc(EMERGENCIA) + '</p>';
  if (!inmediato) cuerpo += '<p><strong>Solo si no hay señales de alarma</strong></p><ol>' + PASOS.map(p => '<li>' + esc(p) + '</li>').join("") + '</ol>';
  cuerpo += "<h2>Cómo reconocerla</h2>\n" + lista(art.reconocer);
  var tituloContexto = ["digestivas", "pollitos", "carencias", "huevo-retenido", "prolapso", "pododermatitis"].includes(art.id) ? "Causas y factores de riesgo" : "Cómo se contagia";
  cuerpo += "<h2>" + tituloContexto + "</h2>\n" + lista(art.contagio);
  cuerpo += "<h2>Cómo prevenirla</h2>\n" + lista(art.prevenir);
  if ((art.cuidadosDeApoyo || []).length) {
    cuerpo += '<h2>Cuidados de apoyo</h2><p>El apoyo no sustituye la consulta veterinaria ni permite asegurar la recuperación.</p>' + lista(art.cuidadosDeApoyo);
  }
  var conRegistro = (art.registro || []).length > 0;
  cuerpo += "<h2>" + (conRegistro ? "Cuándo llamar y a quién avisar" : "Cuándo ir al veterinario") + "</h2>\n" + lista(art.veterinario);
  if (conRegistro) cuerpo += "<h2>Qué datos comunicar</h2>\n" + lista(art.registro);
  cuerpo += '<h2>Huevos, carne y cadáveres</h2><p>' + esc(SEGURIDAD) + '</p>';
  cuerpo += '<h2>Fuentes de consulta</h2><p>' + esc(FUENTES) + '</p>\n<ul>\n' + art.fuentes.map(function (ref) {
    return '<li><a href="' + esc(ref.url) + '">' + esc(ref.nombre) + '</a> · ' + esc(ref.respalda) + ' Consulta del <time datetime="' + esc(ref.consultada) + '">' + esc(ref.consultada) + '</time>.</li>';
  }).join("\n") + '</ul>\n';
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
  cuerpo += '<aside class="enf-margen">' + esc(art.notaEditorial) + '</aside>';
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
    robots: "noindex,follow",
    article: true,
    schema: null,
    main: main,
    extra: '<script src="' + root + 'js/enfermedades.js?v=20261216-alertas"></script>\n'
  });
}

function tarjeta(art, href) {
  var cat = catDe(art.categoria);
  var sints = sintomasDe(art.id);
  var busca = [
    art.titulo, art.resumen, cat.nombre, menuDe(cat),
    data.poblaciones[art.poblacion],
    (art.etiquetas || []).map(etiNombre).join(" "),
    sints.map(function (s) { return s.texto; }).join(" ")
  ].join(" ");
  var tags = (art.etiquetas || []).map(function (e) { return '<li>' + esc(etiNombre(e)) + "</li>"; }).join("");
  var estado = " · En revisión veterinaria";
  var obliga = art.nivelOficial.nivel === "inmediato" ? " · Aviso oficial inmediato" : "";
  return '<article class="enf-card panel" data-enf="' + esc(art.id) + '" data-categoria="' + esc(art.categoria) + '" data-etiquetas="' + esc((art.etiquetas || []).join(" ")) + '" data-sintomas="' + esc(sints.map(function (s) { return s.id; }).join(" ")) + '" data-busca="' + esc(busca) + '">\n' +
    '<p class="enf-meta">' + esc(menuDe(cat)) + " · " + minutosDe(art) + " min" + estado + obliga + "</p>\n" +
    "<h3>" + (art.estado === "publicada" || art.decisionSEO === "B" ? "<a href=\"" + esc(href) + "\">" + esc(art.titulo) + "</a>" : esc(art.titulo)) + "</h3>\n" +
    alcance(art) +
    "<p>" + (esc(art.resumen)) + "</p>\n" +
    (tags ? '<ul class="badges">' + tags + "</ul>\n" : "") +
    "</article>\n";
}


const bienestar = JSON.parse(fs.readFileSync(path.join(SRC, "bienestar.json"), "utf8"));
if (new Set(bienestar.map(f => f.slug)).size !== bienestar.length ||
    bienestar.some(f => !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(f.slug))) {
  throw new Error("Identificadores de bienestar inválidos");
}

function rutaBienestar(f) {
  return "enfermedades/bienestar-" + f.slug + ".html";
}

function indiceBienestar() {
  const grupos = [
    ["Pollos de engorde", "Pollo de engorde ·"],
    ["Gallinas", "Gallina ponedora ·"],
    ["Codorniz japonesa", "Codorniz japonesa ·"]
  ];
  return '<section class="panel" id="bienestar-por-fase" aria-labelledby="enf-bienestar" style="scroll-margin-top:8rem"><h2 id="enf-bienestar">Bienestar por especie y fase</h2><p>Estas fichas orientativas están pendientes de revisión veterinaria. No forman parte del buscador de enfermedades ni identifican la causa de los signos.</p>' +
    grupos.map(([titulo, prefijo]) => '<h3>' + esc(titulo) + '</h3><ul>' + bienestar.filter(f => f.grupo.startsWith(prefijo)).map(f => '<li><a href="' + rutaBienestar(f) + '">' + esc(f.titulo) + '</a> <span class="fine">· ' + esc(f.grupo.split(" · ")[1]) + '</span></li>').join("") + '</ul>').join("") + '</section>\n';
}

function fichaBienestar(f) {
  const vuelta = "../enfermedades.html";
  const main = migas([{href:"../index.html",texto:"Inicio"},{href:vuelta,texto:"Enfermedades"},{texto:f.titulo}]) +
    '<header class="page-hero"><p class="kicker">' + esc(f.grupo) + '</p><h1>' + esc(f.titulo) + '</h1></header>' +
    '<p class="enf-aviso">Orientación educativa. Revisión documental del <time datetime="2026-12-16">16 de diciembre de 2026</time>. Pendiente de revisión veterinaria; no diagnostica ni sustituye una consulta.</p>' +
    '<aside class="enf-oficial" aria-label="Aviso urgente"><p><strong>Si varias aves enferman de golpe o hay muertes repentinas:</strong> avisa de inmediato al servicio oficial local. No toques aves enfermas o cadáveres ni muevas aves, huevos, cama o material. <a href="' + vuelta + '#aviso-urgente">Consultar vías de aviso</a>.</p></aside>' +
    '<article class="panel"><h2>Qué observar</h2><p>' + esc(f.observar) + '</p><h2>Prevención en el manejo</h2><p>' + esc(f.prevenir) + '</p><h2>Qué hacer y cuándo llamar</h2><p>' + esc(f.consulta) + '</p>' +
    '<p><a href="' + vuelta + '#parte-lote">Preparar el parte del lote</a></p><h2>Fuente técnica</h2><p><a href="' + esc(f.url) + '">' + esc(f.fuente) + '</a>' +
    (f.urlComplementaria ? '.</p><p><a href="' + esc(f.urlComplementaria) + '">' + esc(f.fuenteComplementaria) + '</a>' : '') +
    '. No implica revisión o respaldo de la web.</p></article>' +
    '<p><a href="' + vuelta + '#bienestar-por-fase">Volver a bienestar por especie y fase</a></p>';
  return pagina({root:"../",path:"/" + rutaBienestar(f),title:f.titulo,description:f.descripcion,robots:"noindex,follow",main});
}

function indice() {
  var sintomas = data.sintomas.map(function (s) {
    return '<button type="button" class="btn sec" data-sintoma="' + esc(s.id) + '" data-nota="' + esc(s.nota) + '" data-alarma="' + esc(s.alarma ? s.textoAlarma : "") + '" aria-pressed="false">' + esc(s.texto) + "</button>";
  }).join("\n");
  var etiquetas = data.etiquetas.map(function (e) {
    return '<button type="button" class="btn sec" data-etiqueta="' + esc(e.id) + '">' + esc(e.nombre) + "</button>";
  }).join("\n");
  var resultados = publicados().map(function (art) {
    return tarjeta(art, "enfermedades/" + art.id + ".html");
  }).join("");
  var cats = data.categorias.map(function (cat) {
    var n = publicadasDeCategoria(cat.id).length;
    var inner = '<span class="enf-cat-ico">' + ICONOS[cat.id] + '</span><span><strong>' + esc(menuDe(cat)) + '</strong><span class="fine">' + esc(textoCuenta(cat.id)) + "</span></span>";
    if (!n) return '<div class="enf-cat" data-cat="' + esc(cat.id) + '">' + inner + "</div>";
    return '<a class="enf-cat" data-cat="' + esc(cat.id) + '" href="enfermedades/categoria/' + esc(cat.id) + '.html">' + inner + "</a>";
  }).join("\n");
  var schema = JSON.stringify({
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "Enfermedades frecuentes de gallinas y pollos",
    description: "Fichas para pollos y gallinas y orientación específica sobre codornices. Señales de alarma, prevención y consulta veterinaria.",
    inLanguage: "es",
    url: SITIO + "/enfermedades.html",
    isPartOf: { "@type": "WebSite", name: "Granja Rentable", url: SITIO + "/" }
  }, null, 2);
  var cuerpo = "";
  cuerpo += '<nav class="enf-filtros" aria-label="Orientación por especie y producción"><a class="btn sec" href="#engorde">Pollos de engorde</a><a class="btn sec" href="#ponedoras">Gallinas ponedoras</a><a class="btn sec" href="#codornices">Codornices</a><a class="btn sec" href="#parte-lote">Preparar la llamada</a><a class="btn sec" href="#bienestar-por-fase">Bienestar por fase</a></nav>\n';
  cuerpo += '<section class="panel enf-buscador" aria-labelledby="enf-que">\n<h2 id="enf-que">Buscar fichas por signos</h2>\n<p>La lista es parcial. El buscador de gallinas y pollos no diagnostica ni ordena probabilidades. Faltan, entre otras, fichas de laringotraqueítis, cólera aviar, viruela y colibacilosis. Un único resultado no identifica la causa. Las <a href="#codornices">codornices tienen orientación propia</a>.</p>\n<div class="enf-filtros" id="enf-sintomas">\n' + sintomas + '\n</div>\n<label class="enf-label" for="enf-buscar">Signo o palabra clave</label>\n<input id="enf-buscar" class="enf-buscar" type="search" placeholder="Cara hinchada, ácaro, pollito…" autocomplete="off">\n<div class="enf-filtros" id="enf-etiquetas">\n' + etiquetas + '\n</div>\n<p><button type="button" class="btn sec" id="enf-limpiar">Limpiar búsqueda</button> <span id="enf-cuenta" role="status" class="fine"></span></p>\n</section>\n';
  cuerpo += '<div id="enf-consejo" tabindex="-1" class="enf-alerta" role="alert" hidden><strong id="enf-alarma"></strong> ' + esc(ALARMA) + ' <a href="#aviso-urgente">Dónde avisar</a></div>';
  cuerpo += '<div id="enf-resultados" class="enf-grid" hidden>\n' + resultados + "</div>\n";
  cuerpo += '<p id="enf-nota" class="enf-margen" aria-live="polite" hidden></p>';
  cuerpo += "<h2>Las ocho categorías</h2>\n<p class=\"fine\">Hay " + publicados().length + " fichas orientativas, incluidas las señaladas como pendientes de revisión. Elige un signo o una categoría.</p>\n";
  cuerpo += '<div class="enf-cats">\n' + cats + "\n</div>\n";
  cuerpo += `<section class="panel" id="parte-lote" aria-labelledby="enf-parte" tabindex="-1" style="scroll-margin-top:8rem">
<h2 id="enf-parte">Qué contar al veterinario cuando cambia el lote</h2>
<p><strong>Si hay una urgencia, llama ya.</strong> No esperes a completar el registro. Ante muertes repentinas o varias aves enfermas de golpe, <a href="#aviso-urgente">avisa al servicio oficial</a>. Usa solo datos que ya tengas o puedas observar a distancia.</p>
<h3>Una nota por recinto, sin mezclar especies ni edades</h3>
<ul>
<li><strong>Identifica el grupo.</strong> Fecha y hora, recinto, especie, edad y destino. Separa los datos de puesta, engorde y reproducción aunque compartan nave.</li>
<li><strong>Cuenta lo que viste.</strong> Distingue aves presentes, aves que pudiste observar, aves con cambios y bajas registradas. Si solo ves una parte del lote, no conviertas esa muestra en un porcentaje de toda la nave.</li>
<li><strong>Compara periodos iguales.</strong> Indica qué cambió respecto al registro anterior, a qué hora y en qué zona. Si el contador de agua es compartido, no asignes la lectura a un solo grupo. Un dato que falta es «sin medir», no cero.</li>
</ul>
<h3>Ejemplo ficticio: ¿bajó la puesta o cambiaron los descartes?</h3>
<p>En el mismo lote de ponedoras y con dos jornadas completas, ayer se recogieron 40 huevos y se descartaron 2. Hoy se recogieron 40 y se descartaron 7. Los huevos no descartados pasaron de 38 a 33, pero el total recogido no bajó. En la llamada describe el motivo de los descartes si lo conoces. Estas cuentas no identifican una enfermedad ni determinan si los huevos son seguros.</p>
<h3>Prevención: no pierdas de vista el alojamiento</h3>
<p>En las revisiones habituales, anota dónde se repite el problema. En <a href="#engorde">pollos de engorde</a>, localiza la cama húmeda y las dificultades de acceso al agua. En <a href="#ponedoras">ponedoras</a>, diferencia cambios de plumaje y heridas visibles de las variaciones de puesta. En <a href="#codornices">codorniz japonesa</a>, registra golpes tras sobresaltos y obstáculos del recinto. En cada apartado encontrarás la evaluación de bienestar de la EFSA para ese grupo.</p>
<p class="fine">Plantilla para copiar en tu cuaderno: «Recinto y grupo: … · Fecha y hora: … · Desde cuándo: … · Presentes: … · Observadas: … · Con cambios: … · Bajas y periodo: … · Qué cambió respecto a ayer: … · Sin medir: …».</p>
<p><a href="#enf-que">Volver a la búsqueda de gallinas y pollos</a></p>
</section>\n`;
  cuerpo += indiceBienestar();
  cuerpo += orientacionPorEspecie();
  var main = migas([
    { href: "index.html", texto: "Inicio" },
    { texto: "Enfermedades" }
  ]);
  main += '<header class="page-hero">\n<p class="kicker">Zona de enfermedades</p>\n<h1>Enfermedades frecuentes de gallinas y pollos</h1></header>\n';
  main += '<div id="aviso-urgente">' + avisoUrgente("") + "</div>\n";
  main += '<p>Fichas orientativas para reconocer señales, prevenir y saber cuándo llamar al veterinario o avisar a sanidad animal. Es una sección en crecimiento por fases: no están todas las enfermedades ni todas las especies. Hay fichas de bienestar por fase para engorde, ponedoras y codorniz japonesa, no fichas clínicas específicas para codorniz. Patos y pavos no están cubiertos.</p>\n<p class="enf-aviso">' + esc(data.aviso) + "</p>\n\n";
  main += zona("", "enfermedades/categoria/", cuerpo);
  return pagina({
    root: "",
    path: "/enfermedades.html",
    title: "Enfermedades frecuentes de gallinas y pollos",
    description: "Fichas para pollos y gallinas y orientación específica sobre codornices. Señales de alarma, prevención y consulta veterinaria.",
    schema: schema,
    main: main,
    extra: '<script src="js/enfermedades.js?v=20261216-alertas"></script>\n'
  });
}

function paginaCategoria(cat) {
  var listas = publicadasDeCategoria(cat.id);
  var cuerpo = "";
  cuerpo += "<h1>" + esc(cat.nombre) + "</h1>\n";
  cuerpo += cat.id === "viricas" ? avisoUrgente("../../") : avisoBreve("../../");
  cuerpo += '<p>Comprueba la especie y la etapa indicadas en cada ficha. Consulta la <a href="../../enfermedades.html#especies">orientación por especie y producción</a>.</p>\n';
  cuerpo += "<p>" + esc(cat.nota) + "</p>\n";
  cuerpo += '<p class="enf-aviso">' + esc(data.aviso) + "</p>\n";
  if (cat.id === "viricas") {
    // La bronquitis tiene su ficha en respiratorias y también se consulta aquí.
    var viricas = listas.concat(publicados().filter(function (a) {
      return a.id === "bronquitis" && a.categoria !== cat.id;
    }));
    cuerpo += '<h2>Fichas por enfermedad vírica</h2><ul>'
      + viricas.map(function (a) {
        var nombre = a.id === "bronquitis" ? "Bronquitis infecciosa aviar" : a.titulo;
        return '<li><a href="../' + esc(a.id) + '.html">' + esc(nombre) + '</a></li>';
      }).join("")
      + '</ul><p>Estas fichas orientan sobre prevención y cuándo avisar a un veterinario. No incluyen pautas de tratamiento ni dosis.</p>\n';
  }
  if (!listas.length) cuerpo += "<p>Todavía no hay fichas orientativas en esta categoría.</p>\n";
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
    extra: '<script src="../../js/enfermedades.js?v=20261216-alertas"></script>\n'
  });
}

function sitemap() {
  var file = path.join(ROOT, "sitemap.xml");
  var xml = fs.readFileSync(file, "utf8");
  if (!xml.includes("</urlset>")) throw new Error("Falta </urlset> en sitemap.xml");
  var destinos = new Map([[SITIO + "/enfermedades.html", true]]);
  data.articulos.forEach(function (a) {
    destinos.set(SITIO + "/enfermedades/" + a.id + ".html", false);
  });
  data.categorias.forEach(function (cat) {
    destinos.set(SITIO + "/enfermedades/categoria/" + cat.id + ".html", false);
  });
  bienestar.forEach(f => destinos.set(SITIO + "/" + rutaBienestar(f), false));
  destinos.set(SITIO + "/blog/coriza-infecciosa-moquillo-ojos.html", false);
  // Conserva los metadatos de la primera entrada válida y no toca otras secciones.
  var existentes = new Set();
  xml = xml.replace(/\s*<url>\s*<loc>([^<]*)<\/loc>[\s\S]*?<\/url>/g, function (bloque, actual) {
    var loc = actual.trim();
    if (!destinos.has(loc)) return bloque;
    if (!destinos.get(loc) || existentes.has(loc)) return "";
    existentes.add(loc);
    return bloque;
  });
  var nuevas = Array.from(destinos.keys()).filter(function (loc) { return destinos.get(loc) && !existentes.has(loc); });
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

validar(data);
// Un HTML con contenido real no debe volver a un stub fuera de una retirada deliberada.
data.articulos.forEach(function (art) {
  if (art.estado === "publicada" || (art.decisionSEO === "B" && art.reconocer.length && art.prevenir.length)) return;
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
bienestar.forEach(f => fs.writeFileSync(path.join(ROOT, rutaBienestar(f)), sinPendientesEditoriales(fichaBienestar(f))));
sitemap();
console.log("fichas", data.articulos.length);
data.articulos.forEach(function (a) {
  console.log((a.estado === "publicada" ? "Principal " : "Retenida ") + a.id + " " + minutosDe(a) + " min");
});
