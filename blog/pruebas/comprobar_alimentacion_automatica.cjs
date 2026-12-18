'use strict';
// node blog/pruebas/comprobar_alimentacion_automatica.cjs [ruta-del-html-construido]
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const ruta = process.argv[2] || join(__dirname, '../../material-profesional/alimentacion-automatica.html');
const html = readFileSync(ruta, 'utf8');
// Debe estar presente la carcasa de Granja Rentable antes y después de generar.
for (const token of ['<header class="top">', '<nav id="site-nav"', 'class="brand-mark"',
  '<footer class="foot">', '<!-- menu:inicio -->', '<!-- menu:fin -->',
  '<!-- pie-sitio:inicio -->', '<!-- pie-sitio:fin -->', '<h1>', 'name="robots"', 'rel="canonical"']) {
  assert.equal(html.split(token).length,2,token);
}
assert.match(html, /name="robots" content="index,follow"/);
assert.doesNotMatch(html, /\bnoindex\b|class="eq-bar"/);
assert.match(html, /<body data-root="\.\.\/">/);
const scripts = [...html.matchAll(/<script\b[^>]*\bsrc="([^"?]+)[^"]*"/g)].map(m=>m[1]);
assert.deepEqual(scripts,['../js/boot.js','../js/config.js','../js/app.js','../js/site.js']);
assert(html.indexOf('../js/boot.js') < html.indexOf('</head>'));
const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1];
assert(main?.includes('href="/guias.html"'));
assert.doesNotMatch(main, /amazon\.|adsbygoogle|data-publicidad|data-adsterra|afiliados\.html/i);
assert.match(html, /rel="canonical" href="https:\/\/granjarentable\.com\/material-profesional\/alimentacion-automatica\.html"/);
assert.equal((html.match(/<script\b/g)||[]).length,5);
const codigo = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].find(m => m[1].includes("getElementById('autonomia')"));
assert.ok(codigo, 'No se encontró la calculadora');
assert.doesNotMatch(codigo[1], /fetch\(|XMLHttpRequest|localStorage|sessionStorage|document\.cookie/);
const ids = [...html.matchAll(/<input id="([^"]+)"/g)].map(m => m[1]);
assert.deepEqual(ids, ['aves', 'consumo', 'dias', 'util', 'reserva', 'sin-reserva']);
assert.doesNotMatch(html, /<input\b[^>]*\b(?:value|checked)\b/);
let foco;
const nodos = {};
for (const id of ['autonomia', 'resultado', ...ids]) {
  assert.ok(html.includes('id="' + id + '"'));
  nodos[id] = {
    id, value: '', checked: false, hidden: true,
    addEventListener(tipo, fn) { this[tipo] = fn; },
    setAttribute(k, v) { this[k] = v; },
    removeAttribute(k) { delete this[k]; },
    focus() { foco = id; }
  };
}
vm.runInNewContext(codigo[1], { document: { getElementById: id => nodos[id] } });
const { autonomia, resultado, reserva, 'sin-reserva': sinReserva } = nodos;
assert.equal(autonomia.hidden, false);

function enviar(datos, omitirReserva = false) {
  foco = '';
  sinReserva.checked = omitirReserva;
  sinReserva.change();
  assert.equal(reserva.disabled, omitirReserva);
  datos.forEach((v, i) => { nodos[ids[i]].value = String(v); });
  autonomia.input();
  assert.equal(resultado.textContent, '');
  let cancelado = false;
  autonomia.submit({ preventDefault() { cancelado = true; } });
  assert.equal(cancelado, true);
  return resultado.textContent.replace(/[.\u00a0\u202f]/g, '');
}

const uno = enviar([1000, '0,12', 25, 3000], true);
assert.match(uno, /120 kg\/día\nAutonomía total · 25 días/);
assert.match(uno, /sin reserva · 3000 kg/);
const dos = enviar([5000, '0.15', 7, 5250], true);
assert.match(dos, /750 kg\/día\nAutonomía total · 7 días/);
assert.match(dos, /sin reserva · 5250 kg/);
const tres = enviar([1000, ',12', 7, 3000, 360]);
assert.match(tres, /Antes de tocar la reserva · 22 días/);
assert.match(tres, /reserva indicada · 1200 kg/);
assert.match(enviar([10, '0,15', 4, 6, 6]), /Antes de tocar la reserva · 0 días/);
assert.match(enviar([10, '0,15', 4, 6, 7]), /supera/);
assert.equal(foco, 'reserva');
sinReserva.checked = true;
sinReserva.change();
assert.equal(reserva.value, '');
assert.equal(resultado.textContent, '');
assert.equal(reserva['aria-invalid'], undefined);
for (let i = 0; i < 5; i++) {
  for (const invalido of ['', ' ', '0', '-1', 'Infinity', '1e4', '1,2.4', '3.', 'texto']) {
    const d = [1000, '0.12', 10, 3000, 120];
    d[i] = invalido;
    enviar(d);
    assert.equal(resultado.className, 'error');
    assert.equal(foco, ids[i]);
    assert.equal(nodos[foco]['aria-invalid'], 'true');
  }
}
enviar(['10,5', '0.12', 7, 3000], true);
assert.equal(foco, 'aves');
autonomia.reset();
assert.equal(resultado.textContent, '');
assert.equal(reserva.disabled, false);
console.log('Autonomía del silo · dos ejemplos, reserva, datos inválidos y borrado correctos.');
