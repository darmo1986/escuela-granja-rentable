const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const inicio = read('index.html');
const zona = read('app.html');
const banda = inicio.match(/<nav class="apps-bar"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
assert.ok(banda && inicio.indexOf(banda) < inicio.indexOf('data-hero'));
assert.match(banda, /href="app-gallinas\/">Gestión de Gallinas</);
assert.match(banda, /href="app.html#apps-codornices">Apps de codornices</);
assert.ok(banda.includes('href="app.html"'));
assert.match(banda, /<span>Aplicaciones /);
assert.match(zona, /id="apps-codornices" href="app-codornices\/huevos\/"/);
assert.match(zona, /class="app-hub-cover"[^>]*alt="[^"]+"/);
assert.ok(zona.includes('href="app-gallinas/"'));
assert.ok(zona.includes('id="registro-pollos"'));
assert.ok(zona.includes('href="#herramientas-rapidas"') && zona.includes('id="herramientas-rapidas"'));
const cabecera = zona.match(/<section class="app-hub"[\s\S]*?<\/p>/)?.[0];
for (const fragmento of [banda, cabecera]) {
  assert.match(fragmento, /src="img\/logo-claro.svg"[^>]+alt="Granja Rentable"/);
  assert.match(fragmento, /src="img\/apps-avicultura.webp"[^>]+alt="Gallina y codorniz[^"]+"/);
  assert.match(fragmento, /class="apps-ai">Imagen (generada )?con IA</);
}
assert.match(zona, /apps de gallinas y codornices se usan gratis en el navegador/);
assert.match(zona, /Pollos en Android · requiere instalación/);
assert.doesNotMatch(zona, /sin instalar nada/);
const social = 'img/apps-avicultura-social.jpg';
for (const red of ['og', 'twitter']) {
  assert.ok(zona.includes(red+':image" content="https://granjarentable.com/'+social+'"'));
  assert.ok(zona.includes(red+':image:alt" content="Granja Rentable'));
}
for (const [k,v] of Object.entries({type:'image/jpeg',width:1200,height:630})) {
  assert.ok(zona.includes('og:image:'+k+'" content="'+v+'"'));
}
const jpg = fs.readFileSync(path.join(__dirname, '../..', social));
assert.equal(jpg.readUInt16BE(0), 0xffd8);
const frame = jpg.indexOf(Buffer.from([0xff, 0xc0]));
assert.ok(frame > 0);
assert.deepEqual([jpg.readUInt16BE(frame+7),jpg.readUInt16BE(frame+5)], [1200,630]);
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
