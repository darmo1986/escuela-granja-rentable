'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(path.resolve(__dirname, '../../tienda.html'), 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
function destino(search, hash) {
  const state = [];
  vm.runInNewContext(script, { location: { search, hash, replace: v => state.push(v) } });
  return state;
}
for (const hash of ['#pienso-hacer', '#pienso-elegir', '#guia-empezar', '#alimenta-ponedoras'])
  assert.deepEqual(destino('', hash), ['/ebooks/' + hash]);
for (const q of ['?stripe_session=prueba_inerte', '?stripe_cancelado=1'])
  assert.deepEqual(destino(q, '#pienso-hacer'), ['/ebooks/' + q + '#pienso-hacer']);
for (const hash of ['#ebooks', '#gallinas'])
  assert.deepEqual(destino('', hash), ['/ebooks/']);
assert.deepEqual(destino('?q=comedero', ''), []);
assert.match(html, /<a href="\/ebooks\/">/);
assert.doesNotMatch(html, /http-equiv="refresh"|href="\/tienda\//);
console.log('Alias: cuatro fichas, dos retornos inertes, dos anclas heredadas y alternativa sin JS.');
