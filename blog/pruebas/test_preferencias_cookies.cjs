// node blog/pruebas/test_preferencias_cookies.cjs — sin red, sin proveedor real.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const app = fs.readFileSync(path.join(__dirname, '../../js/app.js'), 'utf8');
const inicio = app.indexOf('function gestorDeGoogle()');
const fin = app.indexOf('/* ── Progreso,', inicio);
assert(inicio > 0 && fin > inicio);
const codigo = app.slice(inicio, fin);

function elemento() {
  return {
    dataset: {}, eventos: {}, setAttribute() {}, focus() {},
    addEventListener(tipo, fn) {
      assert(!this.eventos[tipo], 'No duplicar manejadores');
      this.eventos[tipo] = fn;
    },
    pulsar() { this.eventos.click({preventDefault() {}}); }
  };
}
const enlaces = [elemento(), elemento()];
let panel;
const document = {
  querySelectorAll: () => enlaces,
  getElementById: () => panel,
  body: {appendChild(el) { panel = el; }},
  createElement(tipo) {
    assert.equal(tipo, 'dialog');
    const nodos = {};
    return Object.assign(elemento(), {
      querySelector(s) { return nodos[s] ||= elemento(); },
      showModal() { this.open = true; },
      close() { this.eventos.close(); },
      remove() { panel = null; }
    });
  }
};
const window = {};
const contexto = {window, document};
let accesos = 0;
Object.defineProperty(contexto, 'localStorage', {get() { accesos++; throw Error('bloqueado'); }});
for (let i = 0; i < 2; i++) vm.runInNewContext(codigo, contexto);
const retirar = () => panel.querySelector('[data-retirar]');
const cerrar = () => panel.querySelector('[data-cerrar]').pulsar();
enlaces[0].pulsar();
assert(panel.open && retirar().hidden);
assert.doesNotMatch(panel.innerHTML, /<(?:input|iframe|script)\b/i);
assert.match(panel.innerHTML, /href="\/cookies.html"/);
assert.match(panel.innerHTML, /href="\/privacidad.html"/);
cerrar();
let llamadas = 0;
window.googlefc = {callbackQueue: {push(fn) { fn(); }}, showRevocationMessage() { llamadas++; }};
enlaces[1].pulsar();
assert.equal(retirar().hidden, false);
cerrar();
assert.equal(llamadas, 0);
enlaces[0].pulsar();
retirar().pulsar();
assert.equal(llamadas, 1);
assert.equal(panel, null);
for (const falla of ['excepción', 'desaparición']) {
  enlaces[1].pulsar();
  if (falla === 'excepción') window.googlefc.callbackQueue.push = () => { throw Error('sin servicio'); };
  else delete window.googlefc;
  retirar().pulsar();
  assert(retirar().hidden);
  assert.match(panel.querySelector('[role="status"]').textContent, /no está disponible/);
  cerrar();
}
assert.equal(llamadas, 1);
assert.equal(accesos, 0);
assert(!window.googlefc);
console.log('Preferencias comprobadas con y sin gestor, sin acceso al almacenamiento ni retirada implícita.');
