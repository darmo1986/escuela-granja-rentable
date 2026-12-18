/* node blog/pruebas/comprobar_aportes.js · Sin dependencias ni red. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const root = path.join(__dirname, '../..');
const html = fs.readFileSync(path.join(root, 'datos-del-lote/index.html'), 'utf8');
assert.deepEqual(html.match(/<meta name="robots"[^>]+>/g), ['<meta name="robots" content="index,follow">']);
assert.match(html, /rel="canonical" href="https:\/\/granjarentable\.com\/datos-del-lote\/"/);
assert.doesNotMatch(html, /veterinaria-avicola|38\.260 hembras/i);
assert.match(html, /188\.099 registros semanales de 11\.729 gallinas/);
assert.match(html, /38\.260 registros de pedigrí/);
const destino = 'datos-del-lote/';
const mapa = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
assert.equal(mapa.split('<loc>https://granjarentable.com/'+destino+'</loc>').length, 2);
assert(!mapa.includes('<loc>https://granjarentable.com/'+destino+'index.html</loc>'));
const guias = fs.readFileSync(path.join(root, 'guias.html'), 'utf8');
assert.equal(guias.split('data-guide href="'+destino+'"').length, 2);
for (const marca of ['<header class="top">','<footer class="foot">','id="site-nav"','class="brand"','js/boot.js','js/config.js','js/app.js','js/site.js']) {
  assert.equal(html.split(marca).length,2,marca);
}
const bloque = html.match(/<div class="aportes"[\s\S]*?<script>([\s\S]*?)<\/script>/);
assert.ok(bloque);
const campos = Array.from(bloque[0].matchAll(/<input id="([^"]+)"/g), m => m[1]);
assert.deepEqual(campos, ['pienso', 'censo', 'lisina', 'metionina', 'energia']);

// Sustitutos mínimos del formulario. Se ejecuta el script que recibe el navegador.
const elementos = {};
for (const id of ['aportes', 'resultado', 'ejemplo', 'limpiar', 'grupo', ...campos]) {
  assert.ok(bloque[0].includes('id="' + id + '"'));
  elementos[id] = {
    id, value: '', textContent: 'Inicio',
    addEventListener(tipo, fn) { this[tipo] = fn; },
    querySelectorAll() { return campos.map(c => elementos[c]); },
    setAttribute(k, v) { this[k] = v; },
    focus() {}
  };
}
vm.runInNewContext(bloque[1], {document: {getElementById: id => elementos[id]}});
const opciones = new Map(Array.from(bloque[0].matchAll(/<option value="([^"]+)">([^<]+)<\/option>/g),
  m => [m[1], m[2]]));
assert.deepEqual([...opciones.keys()], [
  'pollo', 'gallina', 'reproductora', 'japonesa-puesta', 'japonesa-carne', 'japonesa-repro'
]);

let casos = 0;
function probar(datos, patron, errores = []) {
  assert.equal(datos.length, campos.length);
  campos.forEach((c, i) => { elementos[c].value = datos[i]; });
  elementos.aportes.input({ target: elementos.pienso });
  assert.match(elementos.resultado.textContent, patron, datos.join(' / ') + ' -> ' + elementos.resultado.textContent);
  assert.deepEqual(campos.filter(c => elementos[c]['aria-invalid'] === 'true'), errores);
  casos++;
}
function elegir(id) {
  elementos.grupo.value = id;
  elementos.grupo.selectedOptions = [{ textContent: opciones.get(id) }];
  elementos.aportes.input({ target: elementos.grupo });
  elementos.grupo.change();
  assert.ok(campos.every(c => elementos[c].value === ''));
  assert.ok(campos.every(c => elementos[c]['aria-invalid'] === 'false'));
  assert.ok(campos.every(c => elementos[c].disabled === !id));
  assert.equal(elementos.ejemplo.hidden, id !== 'reproductora');
  assert.doesNotMatch(elementos.resultado.textContent, /mg|kcal|Revisa/);
}
assert.ok(campos.every(c => elementos[c].disabled));
elegir('reproductora');
elementos.ejemplo.click();
assert.match(elementos.resultado.textContent, /Gallina · Reproducción.*100 g.*790 mg.*390 mg.*270 kcal/);
probar(['14,4', '160', '0.84', '0,41', '2800'], /90 g.*756 mg.*369 mg.*252 kcal/);
probar(['12', '120', '', '0', '2700'], /sin dato.*0 mg.*270 kcal/);
for (const e of ['2700', '2.700', ' 2.700 ', '2.700,00', '2700.0', '2700,00']) {
  probar(['12', '120', '0.79', '0,39', e], /100 g.*790 mg.*390 mg.*270 kcal/);
}
for (const e of ['2.700,50', '2700,50', '2700.50']) {
  probar(['12', '120', '0,79', '0.39', e], /790 mg.*390 mg.*270,05 kcal/);
}
probar(['270', '2.700', '0,790', '0.390', '2.700'], /100 g.*790 mg.*390 mg.*270 kcal/);
probar(['2.700,50', '27.005', '', '', '2.700'], /100 g.*270 kcal/);
probar(['1,200', '12', '', '', '2700'], /100 g.*270 kcal/);
probar(['0,1', '100', '0,000001', '', '1000'], /1 g.*menos de 0,001 mg.*1 kcal/);
probar(['50', '100', '3', '2', '5000'], /500 g.*2500 kcal/);
probar(['', '120', '1', '2', '2700'], /Inicio/);
probar(['1', '', '1', '2', '2700'], /Inicio/);

const base = ['12','120','0,79','0,39','2700'];
function rechazar(campo, lista) {
  for (const valor of lista) {
    const datos = [...base];
    datos[campos.indexOf(campo)] = valor;
    probar(datos, /^Revisa/, [campo]);
  }
}
rechazar('censo', ['0', '1.5', '12,0', '2,700', '12.3.456', '9007199254740992']);
rechazar('pienso', ['0', '-12', '2.700', '1.200', '1,200.00', '12,', '1e2', 'NaN', 'Infinity']);
rechazar('energia', ['0', '9', '999', '5000,01', '100000', '2,700', '2.70', '2 700', '2,700.50', '2.7.00', '2.700.50', '2.700,', '2.700,5000000', '2700 kcal', '2e3']);
rechazar('metionina', ['-0,1', '0..3', '00.39', 'abc']);
for (const valor of ['101', '7.900,00', '79', '6']) {
  probar(['12','120',valor,'','2700'], /superan/, ['lisina']);
}
probar(['12','120','50','51','2700'], /superan/, ['lisina','metionina']);
probar(['12','120','3','2,001','2700'], /superan/, ['lisina','metionina']);
probar(['12000','120','','','2700'], /Revisa/, ['pienso','censo']);
probar(['0,01','120','','','2700'], /Revisa/, ['pienso','censo']);
probar(['12','12','-1','0,3.8','2700'], /Revisa/, ['lisina','metionina']);
elementos.limpiar.click();
assert.ok(campos.every(c => elementos[c].value === '' && elementos[c]['aria-invalid'] === 'false'));
assert.equal(elementos.resultado.textContent,'Inicio');
elementos.ejemplo.click();
for (const [id, nombre] of opciones) {
  if (id === 'reproductora') continue;
  elegir(id);
  elementos.ejemplo.click();
  assert.ok(campos.every(c => elementos[c].value === ''));
  probar(['1', '100', '', '', ''], /10 g.*sin dato/);
  assert.ok(elementos.resultado.textContent.startsWith(nombre));
  if (id.startsWith('japonesa-')) {
    probar(['10','100','','',''], /100 g/);
    probar(['10,001','100','','',''], /Revisa/, ['pienso','censo']);
  }
}
elegir('');
assert.match(elementos.resultado.textContent, /Elige la especie/);
console.log('Datos del lote. ' + casos + ' comprobaciones de entradas, seis grupos, borrado y ejemplo exclusivo de reproductoras de gallina.');

// El segundo formulario separa la tanda completa y su subconjunto evaluable.
const tanda = html.match(/<form class="aportes" id="cierre-tanda"[\s\S]*?<script>([\s\S]*?)<\/script>/);
assert.ok(tanda);
const idsTanda = [...tanda[0].matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
const dom = Object.fromEntries(idsTanda.map(id=>[id,{
  value:'', setAttribute(k,v){this[k]=v;}, focus(){}, addEventListener(tipo,fn){this[tipo]=fn;}
}]));
assert.doesNotMatch(tanda[1],/fetch\(|XMLHttpRequest|localStorage|sessionStorage|document\.cookie/);
vm.runInNewContext(tanda[1], {document:{getElementById:id=>dom[id]}});
const formT=dom['cierre-tanda'], especie=dom['especie-tanda'], resultado=dom['informe-tanda'];
const inputsT=['colocados','nacidos','evaluables','clasificados','vinculados'].map(id=>dom[id]);
const evt={preventDefault(){}};
const grupoT=(valor,etiqueta)=>{
  especie.value=valor;
  especie.selectedOptions=[{textContent:etiqueta}];
  especie.change();
  assert.ok(inputsT.every(x=>x.value==='' && x.disabled===!valor));
  assert.equal(dom['ejemplo-tanda'].hidden,valor!=='gallina');
};
const revisarT=(datos,esperado)=>{
  inputsT.forEach((v,i)=>{v.value=String(datos[i]??'');});
  formT.input({target:inputsT[0]});
  assert.match(resultado.textContent,/Datos modificados/);
  formT.submit(evt);
  assert.match(resultado.textContent.replace(/\u00a0/g,' '),esperado,JSON.stringify(datos)+' → '+resultado.textContent);
  assert.equal(inputsT.some(el=>el['aria-invalid']==='true'),resultado.textContent.startsWith('Revisa'));
};
assert.equal(formT.hidden,false);
assert.ok(inputsT.every(x=>x.disabled));
grupoT('gallina','Gallina reproductora');
dom['ejemplo-tanda'].click();
assert.match(resultado.textContent.replace(/\u00a0/g,' '),/84 % \(84 de 100\).*60 %.*90 %.*sin dato.*40.*Falta el recuento/s);
revisarT([100,88,100,95,88],/88 %.*100 %.*95 %.*92,63 %/s);
revisarT([100,84,100,90,84],/84 %.*100 %.*90 %.*93,33 %/s);
revisarT([100,84,60,54,38],/70,37 %.*fuera del subconjunto · 46/s);
revisarT([100,84,60,54,30],/^Revisa.*restantes/);
revisarT([100,0,0,0,0],/0 %.*0 %.*sin dato.*sin dato/s);
revisarT([100,0],/0 %.*sin dato.*sin dato.*sin dato/s);
revisarT([1000000,1,999999],/menos del 0,01 %.*más del 99,99 %/s);
const invalidosT=[[0,0],[1,2],[5],[2,1,3],[2,1,1,2],[3,1,'',0],[2,1,1,'',1],[10,0,5,4,1],[10,6,6,3,4],['1e2',1],['-2',1],['2.0',1],['1,0',1],['9007199254740992',0]];
for(const datos of invalidosT) revisarT(datos,/^Revisa/);
grupoT('japonesa','Codorniz japonesa reproductora');
dom['ejemplo-tanda'].click();
assert.ok(inputsT.every(el=>el.value===''));
revisarT([20,13,16,14,12],/^Codorniz japonesa.*65 %.*80 %.*87,5 %.*85,71 %/s);
formT.reset(evt);
assert.ok(inputsT.every(el=>el.value==='' && el['aria-invalid']==='false'));
assert.equal(especie.value,'japonesa');
grupoT('','');
console.log('Cierre de incubación · '+(9+invalidosT.length)+' casos de recuentos, subconjuntos, precisión y cambios de especie.');
