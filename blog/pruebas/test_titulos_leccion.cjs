// Ejecuta el script real con el catálogo local y sin acceder a la red.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const leer = ruta => fs.readFileSync(path.join(__dirname, '../..', ruta), 'utf8');
const plantilla = leer('leccion.html');
const app = leer('js/app.js');
const curso = JSON.parse(leer('data/curso-web.json'));
const titulo = plantilla.match(/<title>(.*?)<\/title>/)[1];
const carga = plantilla.match(/<article[^>]*id="leccion-dyn"[^>]*>([\s\S]*?)<\/article>/)[1];

async function abrir(busqueda, disponible = true) {
  const host = {innerHTML: carga, dataset: {}};
  const title = {textContent: titulo};
  const document = {
    body: {dataset: {}},
    documentElement: {classList: {add() {}, remove() {}}},
    getElementById: id => id === 'leccion-dyn' ? host : null,
    querySelector: selector => selector === 'title' ? title : null,
    querySelectorAll: () => []
  };
  vm.runInNewContext(app, {
    document, URL, URLSearchParams, location: {search: busqueda},
    window: {addEventListener() {}},
    fetch: async () => ({ok: disponible, json: async () => curso})
  });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal((host.innerHTML.match(/<h1\b/g) || []).length, 1, busqueda);
  return {html: host.innerHTML, titulo: title.textContent};
}

(async () => {
  assert.equal((plantilla.match(/<h1\b/g) || []).length, 1);
  assert.match(carga, /<h1>Lección<\/h1>/);
  for (const [query, ok] of [['', true], ['?id=l-01', true], ['?id=noexiste', true], ['?id=l01', false]]) {
    const vista = await abrir(query, ok);
    assert.match(vista.html, /<h1>Lección<\/h1>/);
    assert.match(vista.html, /No encontramos esa lección/);
    assert.equal(vista.titulo, titulo);
  }
  for (const leccion of curso.lecciones) {
    const vista = await abrir('?id=' + leccion.id);
    assert.equal(vista.titulo, leccion.codigo + ': ' + leccion.titulo + ' | Curso Granja Rentable');
    assert.ok(vista.html.includes('<h1><span class="code">' + leccion.codigo + '</span>'));
  }
  console.log('OK, carga, cuatro estados de error y ' + curso.lecciones.length + ' lecciones.');
})().catch(error => { console.error(error); process.exitCode = 1; });
