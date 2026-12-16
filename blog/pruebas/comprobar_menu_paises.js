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
  ['../js/boot.js','../js/config.js','../js/app.js','../js/site.js']);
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
  hash, textContent: texto, dataset: {alias: attrs.match(/data-alias="([^"]+)"/)?.[1]},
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
assert.deepEqual(enlaces.map(a => a.hash).sort(), fichas.sort());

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
  ['Peru', '#peru'], ['EE. UU.', '#estados-unidos'], ['el-salvador', '#el-salvador']]) {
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
assert.equal(buscar('').length, fichas.length);
location.hash = '#paises';
window.hashchange();
assert.deepEqual(actual(), []);
console.log(fichas.length, 'fichas enlazadas sin JS. Correctas la búsqueda, la navegación y la selección por ancla.');
