'use strict';
// Ejecutar solo el refuerzo de enlaces del pie, sin cargar los demás módulos.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const leer = ruta => fs.readFileSync(path.resolve(__dirname, '../..', ruta), 'utf8');
const codigo = leer('js/site.js').match(/document\.querySelectorAll\("\.foot-brand"\)\.forEach[\s\S]*?\n  \}\);/)[0];
const pie = leer('blog/plantillas/pie-sitio.html');

function completar(html) {
  const primera = html.match(/<ul>([\s\S]*?)<\/ul>/)[1];
  const nuevos = [];
  const buscar = (texto, selector) => [...selector.matchAll(/href="[^"]+"/g)].some(([href]) => texto.includes(href));
  const lista = {
    querySelector: selector => buscar(primera, selector),
    appendChild: li => nuevos.push(li.enlace.href)
  };
  const contenedor = { querySelector: selector => selector === 'ul' ? lista : buscar(html, selector) };
  const document = {
    querySelectorAll: () => [{ textContent: 'Sitio', parentElement: contenedor }],
    createElement: () => ({ appendChild(a) { this.enlace = a; } })
  };
  vm.runInNewContext(codigo, { document, root: '../' });
  return nuevos;
}

assert.deepEqual(completar(pie), [], 'No repetir enlaces de otras columnas en Razas');
const antiguo = '<ul><li><a href="../guias.html">Guías</a></li></ul>';
const enlaces = completar(antiguo);
assert.ok(enlaces.includes('../calculadora.html'), 'Completar los enlaces ausentes del pie antiguo');
assert.ok(!enlaces.includes('../guias.html'), 'Conservar el enlace relativo ya presente');
