'use strict';
// Comprobar el HTML estático y ejecutar su buscador sin dependencias externas.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.resolve(__dirname, '../../normativa-avicola/index.html'), 'utf8');
// Exigir una sola carcasa, también después de regenerar la página.
// La marca intercambia una imagen clara y otra oscura mediante el CSS del sitio.
assert.deepEqual(html.match(/<h1[^>]*>.*?<\/h1>/gs), ['<h1>Normativa avícola por país y escala</h1>']);
for (const tag of ['header','footer','main']) assert.equal(html.match(new RegExp('<'+tag+'[ >]','g'))?.length, 1, tag);
for (const token of ['<body data-root="../">', '<header class="top">', '<footer class="foot">', '<nav id="site-nav"',
  'aria-controls="site-nav"', 'class="brand"', 'class="brand-mark"', 'class="logo-for-dark"', 'class="logo-for-light"',
  'src="../img/logo-claro.svg"', 'src="../img/logo-oscuro.svg"', 'class="js-pais"', 'class="foot-grupos"',
  'class="regreso" href="/guias.html"', 'id="ref-note"']) {
  assert.equal(html.split(token).length - 1, 1, token);
}
for (const nombre of ['menu', 'pie-sitio']) {
  for (const extremo of ['inicio','fin']) {
    const marca = '<!-- ' + nombre + ':' + extremo + ' -->';
    assert.equal(html.split(marca).length - 1, 1, marca);
  }
  const plantilla = fs.readFileSync(path.resolve(__dirname, '../plantillas', nombre + '.html'), 'utf8');
  const limpio = s => s.replace(/ aria-current="page"/g, '').trim();
  assert.ok(limpio(html).includes(limpio(plantilla.replace(/@@RAIZ@@/g, '../'))), nombre);
}
assert.deepEqual([...html.matchAll(/<script\b[^>]* src="([^"?]+)[^"]*"/g)].map(m => m[1]),
  ['../js/boot.js','../js/config.js','../js/app.js','../js/site.js','../js/pwa.js']);
assert.ok(html.indexOf('../js/boot.js') < html.indexOf('</head>'));
assert.ok(html.indexOf('../js/site.js') > html.indexOf('</footer>'));
assert.equal(html.match(/<link rel="canonical"/g)?.length, 1);
assert.ok(html.includes('<link rel="canonical" href="https://granjarentable.com/normativa-avicola/index.html">'));
assert.ok(html.includes('<meta name="robots" content="index,follow">'));
assert.doesNotMatch(html, /noindex|class="sello"|pie-norma/i);

const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
assert.equal(ids.length, new Set(ids).size);
for (const [, destino] of html.matchAll(/href="#([^"]+)"/g)) assert.ok(ids.includes(destino), destino);
const fichas = [...html.matchAll(/<article\b([^>]*)>([\s\S]*?)<\/article>/g)].map(([, attrs, contenido]) => {
  assert.doesNotMatch(attrs, /hidden/);
  assert.match(contenido, /href="#paises"/);
  assert.match(contenido, /href="https:\/\//);
  return '#' + attrs.match(/\bid="([^"]+)"/)[1];
});
const parciales = [...html.matchAll(/<section class="panel parcial" id="([^"]+)"[^>]*>([\s\S]*?)<\/section>/g)]
  .map(([, id, contenido]) => {
    assert.match(contenido, /<h2>[^<]+ · Ficha parcial<\/h2>/);
    assert.match(contenido, /Pendiente\./);
    assert.match(contenido, /datetime="2026-12-16"/);
    assert.match(contenido, /href="#paises"/);
    assert.match(contenido, /href="https:\/\//);
    return '#' + id;
  });
assert.deepEqual(parciales, ['#costa-rica', '#el-salvador', '#guatemala', '#nicaragua']);
assert.equal(fichas.length, 9);
const capacidad = html.match(/<section [^>]+id="capacidad"[^>]*>([\s\S]*?)<\/section>/)[1];
assert.match(capacidad, /href="https:\/\/www.boe.es\/eli\/es\/rd\/2021\/07\/27\/637\/con"/);
// Anexo I, en diezmilésimas de UGM para evitar redondeos binarios.
const factores = new Map([
  ['Pollo de engorde', 30], ['Gallina ponedora', 50], ['Gallina reproductora pesada', 50],
  ['Gallina reproductora ligera', 40], ['Codorniz reproductora o ponedora', 9], ['Codorniz de engorde', 4]
]);
for (const [, fila] of capacidad.matchAll(/<tr>(<td[\s\S]*?)<\/tr>/g)) {
  const [ave, unidad, autoconsumo, reducida] = [...fila.matchAll(/<td data-campo="[^"]+">([^<]+)<\/td>/g)].map(m => m[1]);
  const factor = factores.get(ave);
  assert.equal(Number(unidad.replace(',', '.')), factor / 10000);
  assert.equal(Number(autoconsumo.replace('.', '')), Math.floor(1500 / factor));
  assert.equal(Number(reducida.replace('.', '')), Math.floor(7500 / factor));
  factores.delete(ave);
}
assert.equal(factores.size, 0);
assert.match(html, /<form id="buscador"[^>]* hidden>/);
const lista = html.match(/<ul id="lista-paises">([\s\S]*?)<\/ul>/)[1];
assert.doesNotMatch(lista, /hidden/);

const peru = html.match(/<article id="peru"[^>]*>([\s\S]*?)<\/article>/)[1];
assert.match(peru, /Solo para granjas, el apartado 6\.3\.1\.3/);
assert.match(peru, /senasa\.gob\.pe[^"]*PRO-SCEE-05/);

const controles = {};
for (const id of ['paises', 'buscador', 'buscar-pais', 'resultado']) {
  controles[id] = { addEventListener(tipo, fn) { this[tipo] = fn; } };
}
const input = controles['buscar-pais'];
const location = {hash: '#peru'};
const window = {addEventListener(tipo, fn) { this[tipo] = fn; }};
let foco;
input.focus = () => { foco = input; };
const enlaces = [...lista.matchAll(/<a href="(#[^"]+)"([^>]*)>([^<]+)<\/a>/g)].map(([, hash, attrs, texto]) => ({
  hash, textContent: texto, dataset: {parcial: attrs.match(/data-parcial="([^"]+)"/)?.[1], alias: attrs.match(/data-alias="([^"]+)"/)?.[1]},
  parentElement: {},
  setAttribute(nombre, valor) { this[nombre] = valor; },
  removeAttribute(nombre) { delete this[nombre]; },
  focus() { foco = this; },
  click() {
    controles.paises.click({target: {closest: () => this}});
    assert.ok(enlaces.every(a => !a.parentElement.hidden));
    location.hash = this.hash;
    window.hashchange();
  }
}));
assert.ok(enlaces.length > 0);
assert.deepEqual(enlaces.filter(a => !a.dataset.parcial).map(a => a.hash).sort(), fichas.sort());
assert.deepEqual(enlaces.filter(a => a.dataset.parcial).map(a => a.hash), parciales);
assert.ok(enlaces.filter(a => a.dataset.parcial).every(a => a.textContent === a.dataset.parcial + ' · Parcial'));

const document = {
  getElementById: id => controles[id],
  querySelectorAll: selector => { assert.equal(selector, '#lista-paises a'); return enlaces; }
};
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(script, {document, location, window});
assert.equal(controles.buscador.hidden, false);
const actual = () => enlaces.filter(a => a['aria-current'] === 'location').map(a => a.hash);
assert.deepEqual(actual(), ['#peru']);
function buscar(valor) {
  input.value = valor;
  input.input();
  return enlaces.filter(a => !a.parentElement.hidden);
}
function enviar() {
  let evitado = false;
  controles.buscador.submit({preventDefault: () => { evitado = true; }});
  assert.ok(evitado);
}
for (const [valor, hash] of [['mexico', '#mexico'], ['ESPAÑA', '#espana'], ['espana', '#espana'],
  ['Peru', '#peru'], ['EE. UU.', '#estados-unidos'], ['el-salvador', '#el-salvador'],
  ['Costa Rica', '#costa-rica'], ['GUATEMALA', '#guatemala'], ['nicaragua', '#nicaragua']]) {
  assert.deepEqual(buscar(valor).map(a => a.hash), [hash]);
  enviar();
  assert.deepEqual(actual(), [hash]);
  assert.equal(input.value, '');
}
const varios = buscar('e');
assert.ok(varios.length > 1);
enviar();
assert.equal(foco, varios[0]);
assert.equal(buscar('zzzz').length, 0);
enviar();
assert.equal(foco, input);
assert.match(controles.resultado.textContent, /pendientes/);
assert.equal(buscar('parcial').length, 0);
assert.equal(buscar('').length, fichas.length + parciales.length);
location.hash = '#paises';
window.hashchange();
assert.deepEqual(actual(), []);
console.log(fichas.length, 'fichas iniciales y', parciales.length, 'parciales enlazadas sin JS. Correctas la búsqueda, la navegación y la selección por ancla.');

// Verifica que cada fuente complementaria permanezca junto a la ficha correspondiente.
// Esta prueba es local. No mide ni la disponibilidad ni la vigencia de las normas.
const porPais = new Map([...html.matchAll(/<(article|section)\b[^>]* id="([^"]+)"[^>]*>([\s\S]*?)<\/\1>/g)]
  .map(([, , id, cuerpo]) => [id, cuerpo]));
const acta = fs.readFileSync(path.resolve(__dirname, '../../_documentacion/rebase-fuentes-normativa-20261216.md'), 'utf8');
const enlacesActa = [...acta.matchAll(/^\| ([^|]+?) \| \[.+?\]\((https:\/\/[^)]+)\) \|/gm)];
const idPais = pais => pais.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ /g,'-');
assert.equal(new Set(enlacesActa.map(m => m[2])).size, 33);
assert.equal(enlacesActa.length, 33);
// La ficha de España se amplió el 19 de diciembre, después del acta.
const ampliacionEspana = [
  'https://www.boe.es/buscar/act.php?id=BOE-A-2004-6426',
  'https://www.mapa.gob.es/es/ganaderia/temas/trazabilidad-animal/sitran',
  'https://www.aesan.gob.es/seguridad-alimentaria/higiene-alimentos/huevos-ovoproductos',
];
for (const hash of [...fichas, ...parciales]) {
  const pais = hash.slice(1);
  const esperados = enlacesActa.filter(m => idPais(m[1]) === pais).map(m => m[2]);
  assert.ok(esperados.length > 0, pais);
  if (pais === 'espana') esperados.push(...ampliacionEspana);
  const urls = [...porPais.get(pais).matchAll(/href="(https?:\/\/[^"]+)"/g)].map(m => m[1]);
  assert.deepEqual(urls.sort(), esperados.sort(), pais);
}
const fuentesMain = [...html.match(/<main[^>]*>([\s\S]*?)<\/main>/)[1].matchAll(/href="(https?:\/\/[^"]+)"/g)];
assert.deepEqual(new Set(fuentesMain.map(m=>m[1])), new Set([...enlacesActa.map(m=>m[2]), ...ampliacionEspana]));
assert.match(porPais.get('argentina'), /233\/2026 derogó los incisos d y e/);
assert.match(porPais.get('nicaragua'), /más de 500 aves o lo que determine el Programa/);
assert.doesNotMatch(porPais.get('nicaragua'), /croquis|planos de construcción|Procedimiento%20para%20autorizacion/);
assert.match(html, /Países y territorios pendientes/);
assert.doesNotMatch(porPais.get('el-salvador'), /100 aves|tres inspecciones|asp\.salud/);
const ecuador = porPais.get('ecuador');
assert.match(ecuador, /CZPM-F significa Certificado Zoosanitario de Producción y Movilidad – Funcionamiento/);
assert.match(ecuador, /agricultura familiar campesina/i);
assert.match(ecuador, /#page=16"/);
assert.match(ecuador, /#page=40"/);
const filas = [...ecuador.matchAll(/<tr>(<td[\s\S]*?)<\/tr>/g)].map(m =>
  [...m[1].matchAll(/<td data-campo="[^"]+">([^<]+)<\/td>/g)].map(c => c[1]));
assert.deepEqual(filas.map(fila => fila.slice(1)), [
  ['1 a 100', 'Sí / No'], ['101 a 1.000', 'Sí / Sí'], ['1.001 a 10.000', 'Sí / Sí'],
  ['10.001 a 22.500', 'Sí / Sí'], ['22.501 a 150.000', 'Sí / Sí'], ['Más de 150.000', 'Sí / Sí']
]);
console.log('13 fichas (9 y 4 parciales), 33 direcciones del acta y 3 de la ampliación de España. Seis tramos de Ecuador con nota AFC.');
