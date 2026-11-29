'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
const read = p => fs.readFileSync(path.join(root, p), 'utf8');
const home = read('index.html');
const landing = read('recomendados.html');
const shop = read('tienda/index.html');
const ebooks = read('ebooks/index.html');
const catalogSize = JSON.parse(read('tienda/catalogo.json')).length;

for (const [name, html, expectedBooks] of [['portada', home, 4], ['recomendados', landing, 3]]) {
  const amazon = [...html.matchAll(/<a class="gr-venta-card"[^>]*>/g)].map(m => m[0]);
  const libros = [...html.matchAll(/<a class="gr-venta-card gr-venta-ebook"[^>]*>/g)].map(m => m[0]);
  assert.equal(amazon.length, 7, name + ': siete productos');
  assert.equal(libros.length, expectedBooks, name + ': ' + expectedBooks + ' ebooks');
  assert.equal(new Set(libros.map(a => a.match(/href="ebooks\/#([^"]+)"/)?.[1])).size, expectedBooks, name + ': destinos ebook distintos');
  assert.equal(new Set(amazon.map(a => a.match(/data-banner="([^"]+)"/)?.[1])).size, 7);
  for (const a of amazon) {
    assert.match(a, /data-banner="amazon-[a-z0-9]{10}"/);
    assert.match(a, /amazon\.com\/dp\/[A-Z0-9]{10}\?tag=granjarentabl-20&amp;language=es_US/);
    assert.match(a, /rel="sponsored noopener noreferrer"/);
  }
  for (const a of libros) {
    const id = a.match(/href="ebooks\/#([^"]+)"/)?.[1];
    assert.ok(id && ebooks.includes('id="' + id + '"'), 'ebook existente: ' + id);
    assert.match(a, /data-banner="ebook-[a-z-]+"/);
  }
  const cards = [...html.matchAll(/<a class="gr-venta-card(?: gr-venta-ebook)?"[^>]*>[\s\S]*?<\/a>/g)];
  assert.equal(cards.length, 7 + expectedBooks, name + ': total de tarjetas');
  for (const card of cards) {
    const image = card[0].match(/<img src="([^"]+)"/)?.[1];
    assert.ok(image && fs.existsSync(path.join(root, image)), 'foto local: ' + image);
  }
  assert.ok(html.includes('js/registro-banners.js'), 'registro de clics: ' + name);
}
assert.ok(home.includes('gr-ventas-busqueda') && home.includes('js/banners-ventas.js'));
assert.equal((shop.match(/id="t-rapida"/g) || []).length, 1, 'un único buscador rápido');
assert.ok(shop.includes('Buscar entre ' + catalogSize + ' productos'), 'el buscador indica el tamaño del catálogo');
assert.equal([...shop.matchAll(/ data-t-card data-cat=/g)].length, catalogSize);
assert.ok(shop.length < 360000 + 1900 * Math.max(0, catalogSize - 169), 'presupuesto de tamaño de la tienda por ficha añadida');
assert.ok(read('js/config.js').includes('activo: false'), 'Adsterra desactivado');
assert.ok(!read('js/app.js').includes('bauval.org'), 'sin script Adsterra');
assert.ok(read('js/site.js').includes('searchParams.set("language", "es_US")'));
assert.ok(read('tienda/imagenes-respaldo.js').includes('t-foto-vacia'));
const destacados = [...shop.matchAll(/<article class="t-card" data-t-destacado[^>]*>[\s\S]*?<\/article>/g)];
assert.equal(destacados.length, 14);
const porFoto = new Map();
const catCards = [...shop.matchAll(/<article class="t-card"(?:\s+id="[^"]+")?\s+data-t-card\b[^>]*>[\s\S]*?<\/article>/g)];
assert.equal(catCards.length, catalogSize);
for (const [card] of destacados) {
  const img = card.match(/<img src="([^"]+)"/)?.[1];
  const src = card.match(/<source data-t-foto-movil [^>]+>/)?.[0];
  assert.ok(img && src);
  porFoto.set(img, src);
}
let repetidas = 0;
for (const [card] of catCards) {
  const img = card.match(/<img src="([^"]+)"/)?.[1];
  const src = card.match(/<source data-t-foto-movil [^>]+>/)?.[0];
  assert.equal(src, porFoto.get(img), 'mismo srcset móvil al repetirse la foto, sin cambiar el original');
  if (src) repetidas++;
}
assert.equal(repetidas, 14, '14 coincidencias del catálogo reutilizan la foto móvil');
for (const [card] of destacados) {
  assert.match(card, /<picture><source data-t-foto-movil media="\(max-width: 719px\)" type="image\/webp"/);
  const foto = card.match(/<img src="\.\.\/([^"]+\.webp)"/)?.[1];
  assert.ok(foto && fs.existsSync(path.join(root, foto)));
  const base = foto.slice(0, -5);
  for (const ancho of [416, 704]) {
    const variante = base + '-movil-' + ancho + '.webp';
    assert.ok(card.includes('../' + variante + ' ' + ancho + 'w'));
    assert.ok(fs.statSync(path.join(root, variante)).size < fs.statSync(path.join(root, foto)).size,
      'variante más ligera: ' + variante);
  }
}

assert.ok(read('js/banners-ventas.js').includes('gr-venta-sin-foto'));
function enlacesDeBusqueda(html, cat, consulta) {
  return [...html.matchAll(/<article\b[^<>]*data-cat="([^"]+)"[^<>]*data-q="([^"]+)"/g)]
    .filter(([, categoria, indice]) => categoria === cat && consulta.every(p => indice.includes(p)))
    .map(([, , indice]) => indice.match(/\b[b0][a-z0-9]{9}\b/g)?.at(-1));
}
for (const html of [shop, read('tienda/c/comederos/index.html')]) {
  const pedal = enlacesDeBusqueda(html, 'comederos', ['pedal', 'antirratas']);
  const cubo = enlacesDeBusqueda(html, 'comederos', ['cubo']);
  assert.ok(pedal.includes('b00txw0uqk') && !pedal.includes('b006zunir6'), 'pedal antirratas no devuelve los comederos colgantes');
  assert.ok(cubo.includes('b09bdb4dns') && !cubo.includes('b006zunir6'), 'cubo preserva los kits de cubo');
  assert.deepEqual(enlacesDeBusqueda(html, 'comederos', ['harris']), ['b006zunir6']);
  assert.deepEqual(enlacesDeBusqueda(html, 'comederos', ['b0fk27d1g7']), ['b0fk27d1g7']);
}
for (const html of [shop, read('tienda/c/huevos-y-venta/index.html')]) {
  for (const termino of ['carton', 'huevera']) {
    const resultados = enlacesDeBusqueda(html, 'huevos-y-venta', [termino, 'docena']);
    assert.ok(resultados.includes('b08y5pbz1w') && resultados.includes('b0d324nfv4'), 'la búsqueda encuentra ambas cajas de doce');
    assert.ok(['b09jrgnfss', 'b0dxhlz2zv', 'b0fjrkm9lp'].every(a => !resultados.includes(a)), 'no devuelve el diario ni las etiquetas');
  }
}
console.log('Escaparate: 7 Amazon por página, 4 ebooks en portada y 3 en recomendados, imágenes, clics, fichas del catálogo, buscador, idioma y Adsterra comprobados.');
