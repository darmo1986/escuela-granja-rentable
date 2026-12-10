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

for (const [name, html, expectedBooks] of [['portada', home, 7], ['recomendados', landing, 6]]) {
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
const secciones = new Map(), categorias = new Map();
for (const [card] of catCards) {
  const cat = card.match(/^<article\b[^>]*\bdata-cat="([^"]+)"/)?.[1];
  const sec = card.match(/^<article\b[^>]*\bdata-sec="([^"]+)"/)?.[1];
  assert.ok(cat && sec, 'cada tarjeta declara su categoría y familia');
  categorias.set(cat, (categorias.get(cat) || 0) + 1);
  secciones.set(sec, (secciones.get(sec) || 0) + 1);
}
const selectCategorias = shop.match(/<select id="t-categoria"[^>]*>([\s\S]*?)<\/select>/)?.[1];
const rutas = shop.match(/<nav class="t-rutas"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
assert.ok(selectCategorias && rutas);
const opcionesContadas = [...selectCategorias.matchAll(/<option value="([^"]+)">[^<]*\((\d+)\)<\/option>/g)]
  .map(([, clave, n]) => [clave, Number(n)]);
const rutasContadas = [...rutas.matchAll(/<a href="[^"]*tienda\/#([^"]+)"><strong>[^<]+<\/strong><span>(\d+) referencias<\/span><\/a>/g)]
  .map(([, clave, n]) => [clave, Number(n)]);
const opcionesEsperadas = new Map([...categorias, ...[...secciones].map(([sec, n]) => ['familia-' + sec, n])]);
assert.equal(opcionesContadas.length, opcionesEsperadas.size, 'sin opciones ausentes o duplicadas');
assert.deepEqual(new Map(opcionesContadas), opcionesEsperadas, 'cada opción refleja las tarjetas activas');
assert.equal(rutasContadas.length, secciones.size, 'un mosaico por familia');
assert.deepEqual(new Map(rutasContadas), secciones, 'cada mosaico refleja las tarjetas activas');
assert.match(shop, /href="\.\.\/recomendados\.html">Ver la selección rápida de material y guías/);
assert.match(landing, /<title>Material y guías recomendados \| Granja Rentable<\/title>/);
assert.doesNotMatch(landing, /tres ebooks|3 ebooks|Siete guías prácticas|Siete guías de avicultura/i);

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
const vm = require('node:vm');
const calcSource = read('js/calculadora.js');
const testSource = calcSource.replace(
  '  if (document.readyState === "loading")',
  '  globalThis.probarImporte = importe; globalThis.probarCalculo = calcular;\n  if (document.readyState === "loading")'
);
const calcBox = { document: { readyState: 'loading', addEventListener() {} } };
vm.runInNewContext(testSource, calcBox);
for (const [raw, expected] of [
  ['1500', 1500], ['1,500.00', 1500], ['1.500,00', 1500], ['1 500', 1500],
  ['1\u202f500,50', 1500.5], ['0,52', 0.52], ['0.525', 0.525], ['1,5000', 1.5], ['0', 0], ['', null]
]) assert.equal(calcBox.probarImporte(raw).valor, expected, raw);
for (const raw of ['1,500', '1.500', 'MXN 1500', '0,52 USD', '12 34', '3.4.5', '-5', '1e3']) {
  assert.ok(calcBox.probarImporte(raw).error, raw);
}
const granjaPrueba = {
  clase: 'ponedora', huevosAplica: true, objetivo: 'huevo', inicio: 'pollita', aves: '100',
  mortalidad: '5', meses: '12', precioAve: '7', precioPienso: '0,52',
  precioEtapa: { puesta: '' }, gramos: { puesta: '116' }, huevosAnio: '280',
  instalacion: '1500', anios: '5', manoModo: 'mes', manoMes: '150', otrosMes: '95',
  huevoModo: 'docena', precioHuevo: '2,80', vendibles: '95',
  ventaModo: 'unidad', porcentajeVenta: '0', precioVenta: '0'
};
const calculoBase = calcBox.probarCalculo(granjaPrueba);
assert.equal(calculoBase.ok, true);
assert.equal(calculoBase.costeInst, 300, 'amortización de 1500 durante cinco años');
assert.ok(calculoBase.beneficio < 0, 'la prueba base da pérdidas');
for (const raw of ['1,500.00', '1.500,00', '1 500']) {
  const calculo = calcBox.probarCalculo({ ...granjaPrueba, instalacion: raw });
  assert.equal(calculo.beneficio, calculoBase.beneficio, raw);
}
for (const raw of ['1,500', '1.500', 'MXN 1500']) {
  const calculo = calcBox.probarCalculo({ ...granjaPrueba, instalacion: raw });
  assert.equal(calculo.ok, false);
  assert.equal(calculo.campo, 'instalacion');
}
assert.equal(calcBox.probarCalculo({ ...granjaPrueba, otrosMes: '$95' }).campo, 'otros');
assert.equal(calcBox.probarCalculo({ ...granjaPrueba, precioEtapa: { puesta: '0,52 USD' } }).campo, 'p-puesta');
assert.equal(calcBox.probarCalculo({ ...granjaPrueba, precioEtapa: { puesta: '0' } }).costePienso, 0, 'cero explícito no hereda el precio base');
assert.equal(calcBox.probarCalculo({ ...granjaPrueba, precioHora: 'sin usar', precioEtapa: { puesta: '', arranque: 'sin usar' } }).beneficio, calculoBase.beneficio, 'los importes ocultos no impiden calcular');
assert.ok(calcBox.probarCalculo({ ...granjaPrueba, vendibles: '75' }).costeDocena > calculoBase.costeDocena);
const calcMarkup = read('calculadora.html');
assert.equal((calcMarkup.match(/data-c-importe aria-describedby="ayuda-importes"/g) || []).length, 13);
assert.ok(calcMarkup.includes('id="error-importe"'));
const ledgerSource = read('app-gallinas/app.js');
const ledgerBoot = 'cargar();$("p-fecha").value=hoyISO();$("m-fecha").value=hoyISO();refrescar();';
const inicioLedger = ledgerSource.lastIndexOf(ledgerBoot);
assert.ok(inicioLedger > 0, 'localizar inicio de Gestión de Gallinas');
const mockLedger = new Map();
const ledgerBox = { document: { querySelectorAll() { return []; }, getElementById(id) {
  if (!mockLedger.has(id)) mockLedger.set(id, { addEventListener() {}, set textContent(x) { this.innerHTML = x; } });
  return mockLedger.get(id);
} } };
vm.runInNewContext(ledgerSource.slice(0,inicioLedger) + '\nglobalThis.probarBalance = datos => { DB = datos; gestionStats(); };', ledgerBox);
const ledgerCaso = (puesto, gasto, ingreso) => {
  const f = '2026-11-29';
  ledgerBox.probarBalance({ puestas: puesto ? [{n: puesto, f}] : [], pienso: [],
    movs: [gasto ? {t:'gasto', e:gasto, f} : null, ingreso ? {t:'ingreso', e:ingreso, f} : null].filter(Boolean) });
  return [mockLedger.get('txtCoste').innerHTML, mockLedger.get('kpiCoste').innerHTML];
};
const [balanceVacio, metricaVacia] = ledgerCaso(0,0,0);
assert.match(balanceVacio, /Añade gastos e ingresos/);
assert.match(metricaVacia, /<b>—<\/b>coste por huevo puesto/);
const [sinIngresos, metrica] = ledgerCaso(120,90,0);
assert.match(sinIngresos, /ningún ingreso/);
assert.match(metrica, /<b>0\.75 €<\/b>coste por huevo puesto/);
assert.match(ledgerCaso(120,0,90)[0], /ningún gasto/);
assert.match(ledgerCaso(120,90,90)[0], /se igualan/);
assert.match(ledgerCaso(120,100,90)[0], /gastos anotados superan/);
assert.match(ledgerCaso(120,90,100)[0], /ingresos anotados superan/);
const directoryMarkup = read('criaderos.html');
const directoryScript = [...directoryMarkup.matchAll(/<script>([\s\S]*?)<\/script>/g)]
  .map(m => m[1]).find(s => s.includes('function renderDirectory'));
assert.ok(directoryScript);
const events = {};
const directoryNodes = new Map();
function mockDirectoryNode() {
  return { value: '', hidden: false, attrs: {}, events: {}, classList: { add() {} },
    setAttribute(k, v) { this.attrs[k] = v; }, removeAttribute(k) { delete this.attrs[k]; },
    addEventListener(k, fn) { this.events[k] = fn; } };
}
for (const id of ['buscar','selector-pais','resultados','limpiar-busqueda']) directoryNodes.set(id, mockDirectoryNode());
const foo = directoryNodes.get('buscar');
foo.focus = () => { foo.focused = true; };
directoryNodes.get('selector-pais').add = () => {};
const cardsForTest = ['Codornices de crianza', 'Pollitas rústicas'];
const cardElements = cardsForTest.map(textContent => ({ hidden: false, querySelectorAll() { return [{textContent}]; } }));
['mexico','espana'].forEach((id, i) => directoryNodes.set(id, {hidden: false, querySelectorAll() { return [cardElements[i]]; }}));
const linksForTest = ['México','España'].map((textContent,i) => Object.assign(mockDirectoryNode(),{textContent,hash:i ? '#espana' : '#mexico'}));
const allForTest = Object.assign(mockDirectoryNode(),{hash:'#directorio'});
let directoryUrl = new URL('https://granjarentable.com/criaderos.html?q=codorniz&ref=menu#mexico');
vm.runInNewContext(directoryScript, {
  URL, Option: function () {},
  document: {
    getElementById(id) { return directoryNodes.get(id); },
    querySelector(sel) { return sel === '.tablon' ? mockDirectoryNode() : allForTest; },
    querySelectorAll() { return linksForTest; }
  },
  history: {state:null, replaceState(_state, _title, url) { directoryUrl = new URL(url); }},
  location: { get href() { return directoryUrl.href; }, get hash() { return directoryUrl.hash; },
    set hash(value) { directoryUrl.hash = value; } },
  window: { addEventListener(event, fn) { events[event] = fn; } }
});
assert.equal(foo.value, 'codorniz');
assert.equal(directoryNodes.get('resultados').textContent, '1 ficha en México');
assert.equal(directoryNodes.get('limpiar-busqueda').hidden, false);
foo.value = 'pollitas'; foo.events.input();
assert.equal(directoryUrl.searchParams.get('q'), 'pollitas');
assert.equal(directoryUrl.searchParams.get('ref'), 'menu');
assert.equal(directoryUrl.hash, '#mexico');
assert.match(directoryNodes.get('resultados').textContent, /Sin resultados en México/);
directoryNodes.get('selector-pais').value = '#espana'; directoryNodes.get('selector-pais').events.change();
assert.equal(directoryUrl.hash, '#espana');
assert.equal(directoryNodes.get('resultados').textContent, '1 ficha en España');
directoryNodes.get('limpiar-busqueda').events.click();
assert.equal(directoryUrl.searchParams.has('q'), false);
assert.equal(directoryUrl.hash, '#espana');
assert.equal(foo.focused, true);
directoryUrl = new URL('https://granjarentable.com/criaderos.html?q=codorniz#mexico');
events.popstate();
assert.equal(foo.value, 'codorniz');
assert.equal(directoryNodes.get('resultados').textContent, '1 ficha en México');

const notFound = read('404.html');
const notFoundScript = [...notFound.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).find(s => s.includes('salto-404'));
assert.ok(notFoundScript);
const skip404 = {};
vm.runInNewContext(notFoundScript,{location:{pathname:'/enlace/antiguo',search:'?ref=guia'},document:{getElementById: () => skip404}});
assert.equal(skip404.href,'/enlace/antiguo?ref=guia#contenido');
assert.ok(notFound.includes('href="app.html">Aplicaciones de Granja Rentable'));
const merchMarkup = read('tienda/merchandising/index.html');
assert.match(merchMarkup, /Envíos a México/);
assert.match(merchMarkup, /se pagan al recibir el pedido/);
assert.match(merchMarkup, /20261127\.pdf/);
assert.ok(!merchMarkup.includes('class="merch-equiv"'), 'sin equivalentes duplicados ni estáticos');
const merchSiteSource = read('js/site.js');
const conversionStart = merchSiteSource.indexOf('  function formatoEs(');
const conversionEnd = merchSiteSource.indexOf('  function usdDesdeTexto(', conversionStart);
assert.ok(conversionStart > 0 && conversionEnd > conversionStart);
const conversionContext = { GR: { fx: { MXN: 18.361368, EUR: 0.893421, fecha: '14 de octubre de 2026' } } };
vm.runInNewContext(merchSiteSource.slice(conversionStart, conversionEnd) + '\nglobalThis.convertir = textoEquivalenteUsd;', conversionContext);
assert.match(conversionContext.convertir(24.99, true), /488 MXN · 22,81 €.*27 de noviembre de 2026/);
assert.match(conversionContext.convertir(14.99, true), /292 MXN · 13,68 €.*sin envío ni impuestos/);
assert.match(conversionContext.convertir(24.99, false), /459 MXN · 22,33 €.*El cargo sigue en USD/);
console.log('Escaparate: 7 Amazon por página, 7 ebooks en portada y 6 en recomendados, imágenes, clics, fichas del catálogo, buscador, idioma y Adsterra comprobados.');

const botiquin = read('tienda/c/salud-y-botiquin/index.html');
const catalogo = read('tienda/catalogo.json');
for (const [slug, asin, etiqueta] of [
  ['blu-kote-de-dr-naylor-pulverizador-de-4-oz', 'B000HHS6YS', '76f27e86-a8c6-decc-c987-a06b7462ad53'],
  ['blu-kote-de-dr-naylor-en-aerosol-128-g', 'B078YGGTGJ', '0eac2ecf-e454-59fe-3bb1-a409a182f969'],
]) {
  const aviso = read('tienda/p/' + slug + '/index.html');
  assert.match(aviso, /No recomendado para ponedoras ni aves de carne/);
  assert.ok(aviso.includes('dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=' + etiqueta));
  assert.doesNotMatch(aviso, /data-recomendacion|amazon\.com\/dp\//);
  for (const html of [shop, botiquin, catalogo]) {
    assert.ok(!html.includes(slug) && !html.includes(asin), 'sin recomendación de ' + slug);
  }
}

const hojas = home.match(/<section class="gr-section" id="hojas"[\s\S]*?<\/section>/)?.[0];
assert.ok(hojas, 'la llamada de la portada lleva al formulario de las hojas');
assert.match(hojas, /aria-describedby="hojas-ayuda"/);
assert.match(hojas, /el enlace de descarga aparecerá aquí mismo/);
assert.match(hojas, /Obtener el PDF gratis/);
assert.doesNotMatch(hojas, /Enviarme las hojas/);
const pdfHojas = 'hojas/1-granja-rentable-5-hojas-de-registro.pdf';
assert.ok(read('js/site.js').includes(pdfHojas));
assert.equal(fs.readFileSync(path.join(root, pdfHojas)).subarray(0, 5).toString(), '%PDF-');

// Un enlace de afiliado y una ilustración no verifican la variante vendida.
const camaraRevisada = JSON.parse(catalogo).find(p => p.asin === "B0FHPBX1Z2");
const slugCamara = "camara-de-seguridad-oculview-4g-lte-vision-panoramica-360";
const tituloCamara = "Cámara de seguridad para exteriores";
assert.equal(camaraRevisada.slug, slugCamara);
assert.equal(camaraRevisada.titulo, tituloCamara);
assert.equal(camaraRevisada.url_afiliado, "https://www.amazon.com/dp/B0FHPBX1Z2?tag=granjarentabl-20");
assert.match(camaraRevisada.explicacion.join(" "), /Ilustración orientativa/);
for (const [pagina, asin, indiceNoVerificado] of [
  [shop, "B0FHPBX1Z2", /oculview|\b4g\b|\blte\b|\b360\b/],
  [read("tienda/c/camaras-y-luz-nocturna/index.html"), "B0FHPBX1Z2", /oculview|\b4g\b|\blte\b|\b360\b/],
  [read("tienda/c/ropa-y-proteccion/index.html"), "B01GA7JYYE", /\b2 pairs\b|\bdos pares\b/],
]) {
  const indice = [...pagina.matchAll(/data-q="([^"]+)"/g)]
    .map(m => m[1]).find(s => s.includes(asin.toLowerCase()));
  assert.ok(indice, "ficha encontrable por referencia " + asin);
  assert.doesNotMatch(indice, indiceNoVerificado);
}
const fotoCamara = read("tienda/p/" + slugCamara + "/index.html");
assert.ok(fotoCamara.includes("<h1>" + tituloCamara + "</h1>"));
assert.match(fotoCamara, /Ilustración generada con IA/);
assert.match(fotoCamara, /Si usa conexión móvil/);
assert.doesNotMatch(fotoCamara, /Oculview|visión panorámica 360°|vídeo en directo/);
const fichaGuantes = read("tienda/p/guantes-de-piel-wells-lamont-2-pares/index.html");
assert.match(fichaGuantes, /Si el anuncio incluye varios pares/);
assert.doesNotMatch(fichaGuantes, /Un paquete de dos pares/);
