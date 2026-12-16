'use strict';
// Comprobar el HTML estático y ejecutar su buscador sin dependencias externas.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.resolve(__dirname, '../../normativa-avicola/index.html'), 'utf8');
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
assert.deepEqual(parciales, ['#costa-rica', '#guatemala', '#nicaragua']);
assert.equal(fichas.length, 10);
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

assert.deepEqual(html.match(/<h1[^>]*>.*?<\/h1>/gs), ['<h1>Normativa avícola por país y escala</h1>']);
for (const tag of ['header','footer','main']) assert.equal(html.match(new RegExp('<'+tag+'[ >]','g'))?.length, 1, tag);
assert.ok(html.includes('src="/img/logo-claro.svg"'));
assert.ok(html.includes('<link rel="canonical" href="https://granjarentable.com/normativa-avicola/index.html">'));
assert.ok(html.includes('<meta name="robots" content="index,follow">'));
assert.doesNotMatch(html, /noindex/i);
