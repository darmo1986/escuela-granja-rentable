"use strict";

// Validación editorial previa al renderizado. Las fichas retenidas también se revisan.
const INMEDIATAS = new Set(["gripe-aviar", "newcastle"]);
const LISTADAS = new Set(["bronquitis", "micoplasma", "gumboro", "laringotraqueitis", "clamidiosis",
  "pulorosis", "pullorosis", "tifosis", "hepatitis-viral-pato", "rinotraqueitis-pavo"]);
const SIGNOS = ["cara", "muerte-subita", "paralisis", "sangre-heces", "noche", "plumas", "delgadez",
  "diarrea", "cascara", "no-pone", "cloaca", "cojera", "escamas", "pollito"];
const APOYO = "cuidados-de-apoyo";
const RECLAMO = /\b(?:complet[ao]s?|perfect[ao]s?|todas las enfermedades)\b/i;
const tiene = (obj, k) => Object.prototype.hasOwnProperty.call(obj, k);
const texto = t => typeof t === "string" && t.trim().length > 0;
const lista = (v, min = 0) => Array.isArray(v) && v.length >= min;
const unicos = v => new Set(v).size === v.length;
const normalizar = t => t.normalize("NFKD").toLowerCase().replace(/[\p{M}\p{Cf}]/gu, "").replace(/\s+/g, " ");

function exigir(condicion, mensaje) {
  if (!condicion) throw new Error(mensaje);
}

function fecha(t) {
  if (!texto(t) || !/^\d{4}-\d{2}-\d{2}$/.test(t)) return false;
  const dia = new Date(t + "T00:00:00Z");
  return Number.isFinite(dia.getTime()) && dia.toISOString().slice(0, 10) === t;
}

function ids(elementos, donde) {
  exigir(lista(elementos, 1), "Falta la lista de " + donde);
  const conjunto = new Set();
  for (const e of elementos) {
    exigir(e && texto(e.id) && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(e.id), "Id inválido en " + donde);
    exigir(!conjunto.has(e.id), "Id repetido en " + donde + " · " + e.id);
    conjunto.add(e.id);
  }
  return conjunto;
}

// Red de detección manual. No acredita que un texto sea clínicamente seguro.
// Se normalizan tildes, espacios, signos invisibles y las grafías más habituales.
const CANTIDAD = "(?:\\d+(?:[.,]\\d+)?|\\b(?:un[ao]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|medi[oa]|cuarto))";
const DURACION = CANTIDAD + "\\s*(?:minutos?|horas?|dias?|semanas?|meses?|h)\\b";
const BLOQUEOS = [
  ["pauta de manipulación", /\b(?:aparta al ave|separando las plumas|palpa(?:r)? (?:el |la )?|calor al tacto|extraele|dos veces al mes|unas semanas)\b/],
  ["cantidad", new RegExp(CANTIDAD + "\\s*(?:m[gl]|mcg|[μu]g|u[.]?i|iu|cc|cm3|gr?s?|mililitros?|(?:mili|micro)?gramos?|gotas?|cuchar(?:as?|ad(?:it)?as?)|comprimidos?|tabletas?|capsulas?|pastillas?|pipetas?|sobres?|dosis)\\b")],
  ["concentración", /%|\b(?:por ciento|ppm|ppb|por (?:cada )?litros?|dilucion (?:al|de) \d+|dosis de \d+|(?:m?g|ml|cc)\s*\/\s*(?:l|kg)|concentracion de(?:l)? desinfectante|tiempo de contacto)\b|\d\s*:\s*\d/],
  ["agua de bebida", new RegExp(CANTIDAD + ".{0,55}(?:en|al) (?:el |la )?agua de bebida|agua de bebida.{0,55}" + CANTIDAD)],
  ["retirada", /\b(?:(?:tiempos?|periodos?|dias?|plazos?) de (?:espera|retir(?:o|a(?:da)?)|supresion)|(?:retir(?:o|a(?:da)?)|espera) de \d+)\b/],
  ["vía", /\b(?:via (?:de administracion|oral|topica|parenteral|ocular|nasal|cutanea|bucal|intramuscular)|por via|oralmente|inyec\w+|intramuscular\w*|subcutane\w*|intravenos\w*|intranasal\w*|intraocular\w*|administrar|administra(?:le|les)?|dosificar|dosificacion)\b/],
  ["pauta", new RegExp("(?:tratamiento|trat[ae]r?|medica\\w*|aplica\\w*|cada|durante|por|repetir|desinfecta\\w*|vacuna\\w*)\\b.{0,45}" + DURACION +
    "|" + DURACION + ".{0,20}(?:de tratamiento|de medicacion|seguidos|consecutivos)|\\b(?:duracion del? tratamiento|calendario (?:vacunal|de vacunacion)|pauta vacunal|vacunar (?:el dia|a los)|veces (?:al|por) dia)\\b")],
  ["principio activo", /\b(?:i[bv]ermec?t[iy]?n|amox[yi](?:[cs][iy])?l{1,2}in|enr(?:ofl)?[ou]xa?[cxs]?in|dox[yi][cxs][iy]c?lin|toltra[sz][uo](?:r?il|lir|rin))\w*\b/],
  ["principio activo", /\b(?:sulfadimidin|sulfametazin|sulfaquinoxalin|sulfadiazin|sulfadimetoxin|sulfametoxazol|amproli(?:o|um)|fenbendazol|albendazol|flubendazol|levamisol)\w*\b/],
  ["principio activo", /\b(?:oxitetraciclin|tetraciclin|t[iy]losin|florfenicol|permetrin|fipronil|fluralaner|ciprofloxacin|colistin|eritromicin|diclazuril)\w*\b/],
  ["principio activo", /\b(?:tilmicosin|neomicin|metronidazol|estreptomicin|azitromicin)\w*\b/],
  ["producto", /\b(?:ba[yi]tril|ba[yi]cox|ba[yi]coks|ivomec|ivomek|corid|panacur|exzolt|tylan|terram[yi]cin\w*|virkon|sevin|frontline|cristalmina|betadine|zotal)\b/],
  ["promesa", /\b(?:curar\w*|cura[ns]?|curativ\w*|curacion|diagnostico (?:seguro|garantizado)|remedio infalible)\b/]
];

function revisarTextos(objeto, ruta) {
  if (typeof objeto === "string") {
    const t = normalizar(objeto)
      .replace(/\bno (?:hay |la |se )?curan?\b|no da pasos de cura de la herida/g, "");
    for (const [motivo, patron] of BLOQUEOS) {
      exigir(!patron.test(t), "Revisión manual por posible " + motivo + " en " + ruta);
    }
  } else if (objeto && typeof objeto === "object") {
    for (const [k, v] of Object.entries(objeto)) {
      if (k !== "url") revisarTextos(v, ruta + "." + k);
    }
  }
}

function validarFuentes(a) {
  const n = a.nivelOficial;
  exigir(n && ["inmediato", "lista-segun-pais", "sin-aviso-especifico"].includes(n.nivel) &&
    texto(n.texto) && texto(n.fuente), "Nivel oficial incompleto " + a.id);
  if (INMEDIATAS.has(a.id)) exigir(n.nivel === "inmediato", "Falta nivel inmediato " + a.id);
  if (LISTADAS.has(a.id)) exigir(n.nivel !== "sin-aviso-especifico", "Falta nivel de lista " + a.id);
  if (n.nivel === "inmediato") {
    exigir(!a.etiquetas.includes(APOYO) && !(a.cuidadosDeApoyo || []).length, "Aviso inmediato con cuidados " + a.id);
    exigir(/aviso oficial inmediato/i.test(n.texto) && /sanidad animal/i.test(n.texto) &&
      /no muevas/i.test(n.texto) && texto(a.detallePersonas), "Alarma o riesgo para personas incompleto " + a.id);
  } else if (n.nivel === "lista-segun-pais") {
    exigir(/OMSA/.test(n.texto) && /depende del pa[ií]s/i.test(n.texto), "Aviso por país incompleto " + a.id);
  } else {
    exigir(/OMSA/.test(n.texto) && /locales/i.test(n.texto), "Falta contexto local " + a.id);
  }

  exigir(lista(a.fuentes, 3), "Falta la fuente específica adicional o la del nivel oficial " + a.id);
  const rutas = new Set();
  let oficial = false;
  for (const ref of a.fuentes) {
    exigir(ref && texto(ref.nombre) && texto(ref.respalda) && texto(ref.url) &&
      fecha(ref.consultada) && ref.consultada <= a.actualizado, "Fuente incompleta o sin fecha válida " + a.id);
    let url;
    try { url = new URL(ref.url); } catch { throw new Error("Fuente inválida " + a.id); }
    exigir(/^https:\/\//.test(ref.url) && !url.username && !url.password && url.pathname !== "/", "Fuente inválida " + a.id);
    url.hash = "";
    exigir(!rutas.has(url.href), "Fuente repetida " + a.id);
    rutas.add(url.href);
    if (ref.nombre === n.fuente && /(^|\.)woah\.org$/.test(url.hostname) &&
        /chapitre_oie_listed_disease/.test(url.pathname)) oficial = true;
  }
  exigir(oficial, "Falta referencia a la lista oficial de la OMSA " + a.id);
}

module.exports = function validar(data, bienestar = []) {
  exigir(data?.indexacionClinica === false && data.indexacionVerificada === false,
    "Indexación clínica bloqueada: falta revisión veterinaria real, nominativa y verificable");
  exigir(texto(data.aviso) && /no es un diagnóstico ni un tratamiento/i.test(data.aviso) &&
    /sanidad animal/i.test(data.aviso) && /no muevas/i.test(data.aviso), "Aviso común incompleto");
  const categorias = ids(data.categorias, "categorías");
  const etiquetas = ids(data.etiquetas, "etiquetas");
  const fichas = ids(data.articulos, "fichas");
  const signos = ids(data.sintomas, "signos");
  exigir(!etiquetas.has("natural") && etiquetas.has(APOYO), "Etiqueta de cuidados de apoyo");
  exigir(data.etiquetas.every(e => texto(e.nombre) && (e.id !== APOYO || e.nombre === "Registro del entorno")), "Nombre de etiqueta");
  exigir(data.categorias.every(c => texto(c.nombre) && texto(c.menu) && texto(c.nota)), "Categoría incompleta");
  for (const c of [...data.categorias, ...data.etiquetas]) {
    exigir(!RECLAMO.test([c.nombre, c.menu, c.nota].join(" ")), "Promesa de cobertura " + c.id);
  }
  exigir(data.poblaciones && typeof data.poblaciones === "object", "Faltan poblaciones");
  const codornices = new Set(data.articulos.filter(a => a.poblacion === "codorniz").map(a => a.id));
  const fases = new Set(["engorde-inicial", "engorde-crecimiento", "engorde-final"]);
  for (const a of data.articulos) {
    exigir(["indexacionClinica", "indexacionVerificada"].every(k => !tiene(a, k) || a[k] === false),
      "Indexación clínica bloqueada en " + a.id + ": falta revisión veterinaria verificable");
    exigir(categorias.has(a.categoria), "Categoría " + a.id);
    exigir(tiene(data.poblaciones, a.poblacion) && texto(data.poblaciones[a.poblacion]), "Especie " + a.id);
    exigir((a.categoria === "codorniz") === codornices.has(a.id), "Especie en categoría " + a.id);
    exigir((a.categoria === "engorde-fases") === fases.has(a.poblacion), "Especie o fase de engorde " + a.id);
    exigir(!tiene(a, "declaracion") && !tiene(a, "natural"), "Campo antiguo en " + a.id);
    exigir(["A", "B", "C"].includes(a.decisionSEO) && a.estado === (a.decisionSEO === "B" ? "borrador" : "publicada"),
      "Decisión SEO y estado incompatibles " + a.id);
    for (const campo of ["titulo", "resumen", "metaTitulo", "metaDescripcion", "alcance", "urgencia", "personas", "notaEditorial"]) {
      exigir(texto(a[campo]), "Falta " + campo + " en " + a.id);
    }
    if (tiene(a, "tituloPagina")) exigir(texto(a.tituloPagina) && a.tituloPagina.length <= 60, "Título de página " + a.id);
    exigir(a.titulo.length <= 60 && a.metaTitulo.length <= 60 && a.metaDescripcion.length <= 150, "Límite 60/60/150 en " + a.id);
    exigir(!RECLAMO.test([a.titulo, a.tituloPagina, a.metaTitulo, a.metaDescripcion, a.resumen].join(" ")),
      "Promesa de cobertura " + a.id);
    exigir(fecha(a.actualizado) && (!tiene(a, "fecha") || (fecha(a.fecha) && a.fecha <= a.actualizado)), "Fecha de ficha " + a.id);
    const proxima = a.notaEditorial.match(/Próxima revisión prevista: (\d{4}-\d{2}-\d{2})/);
    exigir(a.notaEditorial.includes("Juan es creador educativo de avicultura.") &&
      a.notaEditorial.includes("no hay revisor veterinario nombrado") &&
      a.notaEditorial.includes("Revisión editorial: " + a.actualizado) && proxima &&
      fecha(proxima[1]) && proxima[1] > a.actualizado, "Autoría o revisión editorial " + a.id);
    for (const campo of ["reconocer", "contagio", "prevenir", "veterinario"]) {
      exigir(lista(a[campo], 2) && a[campo].every(texto), "Contenido de " + campo + " en " + a.id);
    }
    exigir(lista(a.etiquetas) && unicos(a.etiquetas) && a.etiquetas.every(e => etiquetas.has(e)), "Etiqueta " + a.id);
    if (tiene(a, "cuidadosDeApoyo")) exigir(lista(a.cuidadosDeApoyo) && a.cuidadosDeApoyo.every(texto), "Cuidados " + a.id);
    validarFuentes(a);
    exigir(a.etiquetas.includes(APOYO) === Boolean(a.cuidadosDeApoyo?.length), "Etiqueta y cuidados incompatibles " + a.id);
    for (const img of a.imagenes || []) exigir(texto(img.alt) && !img.src && !img.url, "Imagen o alt " + a.id);
    for (const r of a.relacionados || []) exigir(r !== a.id && fichas.has(r) && codornices.has(r) === codornices.has(a.id), "Relacionado " + a.id);
    for (const r of a.recursos || []) exigir(texto(r.nombre) && /^\/[a-z0-9-]+(?:\/[a-z0-9-]+)*\.html(?:#[a-z0-9-]+)?$/.test(r.url) &&
      !/vacun/i.test(r.url), "Recurso interno " + a.id);
  }
  exigir(SIGNOS.every(id => signos.has(id)), "Falta uno de los 14 signos");
  for (const s of data.sintomas) {
    exigir(texto(s.texto) && texto(s.nota) && typeof s.alarma === "boolean", "Signo o alarma incompleta " + s.id);
    if (SIGNOS.includes(s.id)) exigir(s.alarma === !["plumas", "escamas"].includes(s.id), "Alarma incorrecta " + s.id);
    exigir(s.alarma ? texto(s.textoAlarma) : !s.textoAlarma, "Signo sin alarma coherente " + s.id);
    exigir(lista(s.articulos, 2) && unicos(s.articulos) && s.articulos.every(id => fichas.has(id) && !codornices.has(id)), "Referencias del signo " + s.id);
  }
  exigir(data.categorias.every(c => data.articulos.some(a => a.categoria === c.id)), "Categoría sin fichas");
  exigir([...fases].every(p => data.articulos.some(a => a.poblacion === p)), "Falta una fase de engorde");
  for (const anexo of bienestar) {
    exigir(["indexacionClinica", "indexacionVerificada"].every(k => !tiene(anexo, k) || anexo[k] === false),
      "Indexación clínica bloqueada en bienestar " + anexo.slug);
    if (anexo.ficha) {
      const especie = anexo.grupo.startsWith("Codorniz japonesa");
      exigir(fichas.has(anexo.ficha) && codornices.has(anexo.ficha) === especie, "Enlace del anexo " + anexo.slug);
    }
    revisarTextos(anexo, "bienestar." + anexo.slug);
  }
  revisarTextos(data, "datos");
  exigir(data.articulos.every(a => lista(a.registro, 3) && a.registro.every(texto)), "Registro insuficiente");
};
