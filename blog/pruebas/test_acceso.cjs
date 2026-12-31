// Desde la raíz, node blog/pruebas/test_acceso.cjs. Sin red, sesiones ni envíos.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const leer = f => fs.readFileSync(path.resolve(__dirname, '../..', f), 'utf8');
const registro = leer('registro.html');
const modal = leer('js/auth.js');
const formulario = registro.match(/<form\b[^>]*id="form-auth"[^>]*>[\s\S]*?<\/form>/)[0];

assert.doesNotMatch(formulario, /data-gr-form|novalidate/i);
const clave = formulario.match(/<input\b[^>]*type="password"[^>]*>/)[0];
assert.doesNotMatch(clave, /\sname\s*=/i);
assert.match(clave, /\brequired\b/);
assert.match(formulario, /type="checkbox"[^>]*required/);
assert.match(formulario, /id="btn-submit"[^>]*disabled/);
assert.match(registro, /id="registro-google"[^>]*hidden/);
assert.match(registro, /<button type="button" id="link-login" disabled>Entrar<\/button>/);
assert.match(modal, /id="auth-google"[^>]*hidden/);
assert.match(modal, /ext\.google === true/);
assert.doesNotMatch(modal + registro, /Google se activará|SETUP\.md/);

const inicio = registro.indexOf('(function(){', registro.indexOf('var SUPABASE_ANON_KEY'));
const codigo = registro.slice(inicio, registro.indexOf('</script>', inicio));
async function probar(google, conCliente = true) {
  const nodos = {};
  const obtener = id => nodos[id] ||= {
    hidden: id === 'registro-google', disabled: id === 'btn-submit',
    closest() { return this; }, addEventListener(tipo, fn) { this[tipo] = fn; }
  };
  const auth = { getSession: async () => ({ data: { session: null } }) };
  const fetch = async () => ({ ok: true, json: async () => ({ external: { google } }) });
  vm.runInNewContext(codigo, {
    document: { getElementById: obtener }, SUPABASE_URL: 'https://test.invalid',
    SUPABASE_ANON_KEY: 'test', fetch,
    window: { fetch, supabase: conCliente ? { createClient: () => ({ auth }) } : null }
  });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(obtener('registro-google').hidden, !conCliente || google !== true);
  assert.equal(obtener('btn-submit').disabled, !conCliente);
  assert.equal(obtener('link-login').disabled, !conCliente);
  if (!conCliente) return;
  for (const alta of [false, true]) {
    obtener('link-login').click({ preventDefault() {} });
    assert.equal(obtener('auth-nombre').required, alta);
  }
}
Promise.all([probar(true), probar(false), probar('true'), probar(null), probar(true, false)])
  .then(() => console.log('OK. Acceso, registro y disponibilidad de Google.'))
  .catch(error => { console.error(error); process.exitCode = 1; });
