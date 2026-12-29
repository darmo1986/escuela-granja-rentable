// node blog/pruebas/test_privacidad_ref.cjs — todo se ejecuta en memoria.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const leer = nombre => fs.readFileSync(path.join(__dirname, '../../js', nombre), 'utf8');
const boot = leer('boot.js');
const site = leer('site.js');

function probar(consulta, bloquear = false) {
  const inicio = 'https://granjarentable.com/blog/';
  const location = new URL(inicio + consulta + '#apartado');
  const state = {volver: 1};
  const history = {state, replaceState(actual, titulo, url) {
    assert.equal(actual, state);
    if (bloquear) throw Error('historial bloqueado');
    location.href = url;
  }};
  const valores = new Map([['gr_ref', 'prueba@example.org'], ['gr_progreso', '{}']]);
  const localStorage = {
    getItem: k => valores.get(k),
    setItem: (k, v) => valores.set(k, v),
    removeItem(k) {
      if (bloquear) throw Error('almacenamiento bloqueado');
      valores.delete(k);
    }
  };
  let borrada = false;
  const document = {
    documentElement: {classList: {add() {}}, dataset: {}, setAttribute() {}},
    body: {getAttribute: () => '../'},
    get cookie() {
      if (bloquear) throw Error('cookies bloqueadas');
      return 'otra=1; gr_ref=prueba%40example.org';
    },
    set cookie(v) {
      assert.match(v, /^gr_ref=; Max-Age=0; Path=\//);
      borrada = true;
    }
  };
  const ctx = {URL, URLSearchParams, location, history, document, localStorage, window: {}, navigator: {}};
  vm.runInNewContext(boot, ctx);
  const fin = site.indexOf('  function slug(');
  assert(fin > 0);
  vm.runInNewContext(site.slice(0, fin) + 'window.enlace = storeUrl("#uno");})();', ctx);
  assert.equal(ctx.window.enlace, 'https://granjarentable.com/ebooks/#uno');
  assert.equal(valores.get('gr_progreso'), '{}');
  assert.equal(valores.has('gr_ref'), bloquear);
  assert.equal(borrada, !bloquear);
  return location.search + location.hash;
}
assert.equal(probar('?ref=prueba%40example.org&pais=ES&x=a%20b&ref=DEMO'), '?pais=ES&x=a%20b#apartado');
assert.equal(probar('?%72ef=DEMO'), '#apartado');
assert.equal(probar('?otro_ref=123&origen=test'), '?otro_ref=123&origen=test#apartado');
assert.equal(probar('?ref=DEMO', true), '?ref=DEMO#apartado');
assert.doesNotMatch(site, /readRef\(|saveRef\(|searchParams\.set\("ref"/);
assert.match(site, /data\.ref = ""/);
assert.match(site, /data\.origen = .*\? "test" : location\.origin \+ location\.pathname;/);
console.log('Comprobados limpieza de ref, conservación del resto y bloqueo del navegador.');
