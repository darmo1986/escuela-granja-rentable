const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const inicio = read('index.html');
const zona = read('app.html');
const banda = inicio.match(/<nav class="apps-bar"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
assert.ok(banda && inicio.indexOf(banda) < inicio.indexOf('data-hero'));
assert.match(banda, /href="app-gallinas\/">App de gallinas</);
assert.match(banda, /href="app.html#apps-codornices">Apps de codornices</);
assert.ok(banda.includes('href="app.html"'));
assert.match(zona, /id="apps-codornices" href="app-codornices\/huevos\/"/);
assert.match(zona, /class="app-hub-cover"[^>]*alt="[^"]+"/);
assert.ok(zona.includes('href="app-gallinas/"'));
assert.ok(zona.includes('id="registro-pollos"'));
assert.ok(zona.includes('href="#herramientas-rapidas"') && zona.includes('id="herramientas-rapidas"'));
const carrusel = inicio.match(/<section class="gr-hero"[^>]*>([\s\S]*?)<\/section>/)?.[1];
for (const uso of ['huevos','carne']) {
  const ruta = 'app-codornices/'+uso+'/';
  assert.ok(carrusel.includes('href="/'+ruta+'"'));
  assert.ok(zona.includes('href="'+ruta+'"'));
  assert.ok(read(ruta+'index.html').includes('<h1'));
  const anterior = 'registro-codorniz-'+uso+'.html';
  for (const html of [inicio, zona, read('js/hero.js'), read('js/site.js'), read('sitemap.xml')]) {
    assert.ok(!html.includes(anterior), anterior);
  }
  const salto = read(anterior);
  const destino = 'https://granjarentable.com/'+ruta;
  assert.ok(salto.includes('name="robots" content="noindex,follow"'));
  assert.ok(salto.includes('rel="canonical" href="'+destino+'"'));
  assert.ok(salto.includes('http-equiv="refresh" content="0; url='+destino+'"'));
  assert.ok(salto.includes('<a href="'+destino+'"'));
}
console.log('OK: banda fija, zona de apps, enlaces directos del carrusel y compatibilidad de las dos rutas antiguas.');
