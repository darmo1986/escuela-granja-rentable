/* node blog/pruebas/comprobar_zona_academica.cjs · sin paquetes externos */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const root = path.join(__dirname, '../..');
const html = fs.readFileSync(path.join(root, 'zona-academica-avicola/index.html'), 'utf8');
assert.deepEqual(html.match(/<meta name="robots"[^>]+>/g), ['<meta name="robots" content="index,follow">']);
assert.match(html, /rel="canonical" href="https:\/\/granjarentable\.com\/zona-academica-avicola\/"/);
assert.equal(html.match(/<h1\b/g).length, 1);
assert.match(html, /Juan es creador educativo de avicultura\. No es veterinario ni avicultor en activo\./);
assert.match(html, /href="\/datos-del-lote\/#calcular"/);
const datos = path.join(root, 'datos-del-lote/index.html');
if (fs.existsSync(datos)) assert.match(fs.readFileSync(datos, 'utf8'), /id="calcular"/);
const destino = 'zona-academica-avicola/';
const mapa = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
assert.equal(mapa.split('<loc>https://granjarentable.com/'+destino+'</loc>').length, 2);
assert(!mapa.includes('<loc>https://granjarentable.com/'+destino+'index.html</loc>'));
const guias = fs.readFileSync(path.join(root, 'guias.html'), 'utf8');
assert.equal(guias.split('data-guide href="'+destino+'"').length, 2);
for (const marca of ['<header class="top">','<footer class="foot">','id="site-nav"','class="brand"','js/boot.js','js/config.js','js/app.js','js/site.js']) {
  assert.equal(html.split(marca).length,2,marca);
}
const ids = Array.from(html.matchAll(/\sid="([^"]+)"/g), m=>m[1]);
assert.equal(ids.length, new Set(ids).size);
for (const [,anchor] of html.matchAll(/(?:href="#|for="|aria-describedby="|aria-controls=")([^"]+)"/g)) {
  for (const id of anchor.split(/\s+/)) assert.ok(ids.includes(id), 'Falta el destino '+id);
}

// Ejecutar los scripts de los formularios tal como se entregan al navegador.
class Elemento {
  constructor(tag='') {
    this.tag=tag;
    this.value='';
    this.callbacks={};
    this.textContent='';
  }
  set value(valor){ this.str=String(valor); }
  get value(){ return this.str; }
  set textContent(text){ this.text=text; this.children=[]; }
  get textContent(){ return this.text; }
  append(child){ this.children.push(child); }
  querySelectorAll(tag){
    return this.children.flatMap(e=>e.tag===tag ? [e] : e.querySelectorAll(tag));
  }
  addEventListener(event, callback){ this.callbacks[event]=callback; }
  emit(event){ this.callbacks[event]({preventDefault(){}}); }
  setAttribute(name,val){ this[name]=val; }
  removeAttribute(name){ delete this[name]; }
  focus(){}
}
const dom=Object.fromEntries(ids.map(id=>[id,new Elemento()]));
const calculo=dom['aritmetica-form'], selector=dom['indicador-opcion'];
const cobertura=dom['cobertura-form'];
const campos=Array.from(html.matchAll(/<input name="(presentes|observadas|hallazgo)"/g), m=>m[1]);
assert.deepEqual(campos,['presentes','observadas','hallazgo']);
const datosCobertura=Object.fromEntries(campos.map(c=>[c,new Elemento('input')]));
cobertura.elements={namedItem:c=>datosCobertura[c]};
const opciones=Array.from(html.match(/<select id="indicador-opcion"[\s\S]*?<\/select>/)[0].matchAll(/<option value="([^"]+)"/g), m=>m[1]);
assert.deepEqual(opciones,['muerte','puesta','conversion','masa','incubacion','cv','consumo']);
const formulas=Array.from(html.matchAll(/data-indicador><h3>[^<]*<\/h3><p>([^<]+)<\/p>/g), m=>({textContent:m[1]}));
assert.equal(formulas.length,opciones.length);
selector.value=opciones[0];
selector.selectedIndex=0;
const especies=[...html.match(/<section id="especies">[\s\S]*?<\/section>/)[0].matchAll(/<h3>([^<]+)<\/h3>/g)].map(m=>({textContent:m[1],closest:()=>null}));
const seccion={id:'especies',querySelector:()=>({textContent:'Indicadores por especie'}),querySelectorAll:q=>q.includes('article.ac-card h3')?especies:[]};
const document={
  createElement:tag=>new Elemento(tag),
  querySelector:id=>dom[id.slice(1)],
  querySelectorAll:query=>query==='[data-indicador] p' ? formulas : query==='.ac-main>section'?[seccion]:[]
};
const scripts=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g), m=>m[1]);
assert.equal(scripts.length,2);
for (const code of scripts) vm.runInNewContext(code,{document},{timeout:2000});
assert.equal(calculo.hidden,false);
assert.equal(cobertura.hidden,false);

assert.equal(especies.length,3);
for (const [i,consulta] of ['POLLO','reproductora','japonesa codorniz'].entries()) {
  dom['tema-academico'].value=consulta;
  dom['tema-academico'].emit('input');
  const results=dom['tema-resultados'].querySelectorAll('a');
  assert.equal(results.length,1);
  assert.equal(results[0].href,'#especies-entrada-'+i);
  assert.equal(results[0].textContent,especies[i].textContent);
}
let casos=0;
function probar(indicador, valores, esperado){
  selector.selectedIndex=opciones.indexOf(indicador);
  selector.value=indicador;
  selector.emit('change');
  const formula=formulas[selector.selectedIndex];
  assert.ok(dom['formula-activa'].textContent.includes(formula.textContent));
  const inputs=dom['aritmetica-campos'].querySelectorAll('input');
  if (valores===null) dom['aritmetica-ejemplo'].emit('click');
  else {
    assert.equal(inputs.length,valores.length);
    inputs.forEach((v,i)=>{v.value=String(valores[i]);});
    calculo.emit('submit');
  }
  const msg=dom['aritmetica-resultado'].textContent;
  assert.ok(msg.startsWith(esperado),[indicador,valores,msg,esperado].join(' / '));
  calculo.emit('input');
  assert.match(dom['aritmetica-resultado'].textContent,/^Valores modificados/);
  calculo.emit('reset');
  assert.ok(dom['aritmetica-campos'].querySelectorAll('input').every(el=>el.value===''));
  assert.equal(dom['aritmetica-resultado'].textContent,'Introduce los datos.');
  casos++;
}
const ejemplos=['2,5 %.','80 %.','1,6 kg/kg.','48 g/hembra-día.','11 %.','10 %.','70 g/ave-día.'];
opciones.forEach((clave,i)=>probar(clave,null,ejemplos[i]));
probar('muerte',[25,1000],'2,5 %.');
probar('muerte',[0,200],'0 %.');
probar('muerte',[1,4000000],'Menos de 0,0001 %.');
probar('puesta',[80,100],'80 %.');
probar('puesta',[102,100],'102 % (revisa');
probar('conversion',[1600,1000],'1,6 kg/kg.');
probar('masa',[80,100,60],'48 g/hembra-día.');
probar('incubacion',[60,'53,4'],'11 %.');
probar('cv',['100;100;100'],'0 %.');
probar('cv',['1,5; 2 ; 2.5'],'25 %.');
probar('consumo',[7,100,1],'70 g/ave-día.');
probar('consumo',[14,100,2],'70 g/ave-día.');
probar('consumo',['13,86','100;98',2],'70 g/ave-día.');
for (const [clave,datos] of Object.entries({
  muerte:[[5,0],[11,10],[-1,10],[1,1.5],['1e2',500],[1,'9007199254740992']],
  puesta:[[1,0],[NaN,10],['',10],[1,'0,7']],
  conversion:[[1,0],['1.600',1000],['-2',4]],
  masa:[[80,100,-1],[80,0,60],[1,10,'']],
  incubacion:[[60,61],[0,0],[60,0]],
  cv:[['100'],['100;x'],['100;'],['100;0']],
  consumo:[[1,10,0],[1,'100;98',3],[1,'100;',2],[1,0,3],[1,10,0.5],['',10,1]]
})) for (const valores of datos) probar(clave,valores,'Sin dato.');

function revisarCobertura(valores,patron){
  if (valores===null) dom['cobertura-ejemplo'].emit('click');
  else {
    campos.forEach((c,i)=>{datosCobertura[c].value=String(valores[i]);});
    cobertura.emit('submit');
  }
  assert.match(dom['cobertura-resultado'].textContent.replace(/\s+/g,' '),patron);
  cobertura.emit('reset');
  assert.equal(dom['cobertura-resultado'].textContent,'Introduce los recuentos.');
  casos++;
}
revisarCobertura(null,/15 % \(12 de 80\).*80 % \(80 de 100\)/);
revisarCobertura([100,45,9],/20 % \(9 de 45\).*45 % \(45 de 100\)/);
revisarCobertura([100,45,0],/0 % \(0 de 45\)/);
revisarCobertura([100,0,''],/sin dato.*Cobertura de 0 %/);
revisarCobertura([0,0,0],/Sin dato/);
revisarCobertura([100,120,0],/no pueden superar a las presentes/);
revisarCobertura([100,12,13],/no pueden superar a las observadas/);
revisarCobertura([100,12,''],/Faltan recuentos/);
revisarCobertura([100,'12,5',1],/Usa solo enteros/);
revisarCobertura([1000000,1,1],/menos del 0,01 %/);
probar('muerte',[9999999,10000000],'Más de 99,9999 %.');
probar('puesta',[10000001,10000000],'Más de 100 % (revisa');
probar('conversion',['01.600',1],'Sin dato.');
revisarCobertura([100,80,12],/Sin evaluar · 20. Recuento posible de 12 a 32 sobre 100/);
revisarCobertura([100,45,9],/9 a 64 sobre 100/);
revisarCobertura([100,100,2],/Evaluación completa/);
revisarCobertura([1000000,999999,999998],/más del 99,99 %.*más del 99,99 %.*999998 a 999999/);
revisarCobertura([9007199254740991,9007199254740990,9007199254740990],/9007199254740990 a 9007199254740991/);
console.log('Zona académica · '+casos+' casos de indicadores y cobertura superados.');
