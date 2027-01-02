const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = process.env.COPIAS_ROOT || path.resolve(__dirname, '../..');
const read = file => fs.readFileSync(path.join(root, 'js', file), 'utf8');
const readText = async blob => blob && blob.text();
const settle = () => new Promise(resolve => setImmediate(resolve));

function storage(mode) {
  const values = new Map();
  return {
    getItem(key) { if (mode === 'read') throw new Error('blocked read'); return values.get(key) ?? null; },
    setItem(key, value) { if (mode === 'write') throw new Error('blocked write'); if (mode !== 'noop') values.set(key, value); }
  };
}
function UI(store, allow = true) {
  let download, reloads = 0;
  const nodes = new Map(), windowEvents = new Set();
  const element = () => ({
    value:'', textContent:'', events:{}, add(){}, append(){}, click(){}, validity:{valid:true},
    get valueAsDate(){return this.value ? new Date(this.value + 'T00:00:00Z') : null;},
    addEventListener(name, fn){this.events[name]=fn;}
  });
  const get = id => { if (!nodes.has(id)) nodes.set(id, element()); return nodes.get(id); };
  const labels = ['Día','Aves','Huevos','Rotos','Kg','Precio','Agua','Nota'];
  const rows = ['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo']
    .map(d => ({cells:[{textContent:d}, ...Array.from({length:7},element)]}));
  const document = {
    getElementById:get, createElement:element,
    querySelector:() => ({tBodies:[{rows}],tHead:{rows:[{cells:labels.map(textContent => ({textContent}))}]}}),
    querySelectorAll:() => [{id:'c-aves',type:'text',
      get value(){return get('c-aves').value;},cloneNode(){return element();}
    }]
  };
  const ctx = {
    document, localStorage:store, Option:class {}, confirm:() => allow, Blob,
    URL:{createObjectURL(blob){download=blob;return 'blob:ficticio';},revokeObjectURL(){}},
    window:{addEventListener(n){windowEvents.add(n);},removeEventListener(n){windowEvents.delete(n);}},
    location:{reload(){reloads++;}}, setTimeout(){}, clearTimeout(){}, saveTimer:0,
    $:get, STORE:'gr_calc_rentabilidad', copiaEditada:false
  };
  return {
    ctx,get,windowEvents,
    date(value){get('fecha-semana').value=value;get('fecha-semana').events.change();},
    async import(id, text){const f=get(id);f.files=[{text:async()=>text}];f.events.change();await settle();},
    download:() => download, reloads:() => reloads
  };
}
function weekly(store, allow) {
  const ui=UI(store,allow);vm.runInNewContext(read('hoja-semanal.js'),ui.ctx);
  ui.date('2026-12-14');return ui;
}
function calculator(store, allow) {
  const ui=UI(store,allow), src=read('calculadora.js');
  const start=src.includes('    function copiaValida') ? src.indexOf('    function copiaValida') : src.indexOf('    var btnExpCalc');
  const end=src.indexOf('    $("btn-print")',start);
  assert.ok(start>=0 && end>start);
  const captureStart=src.indexOf('  function capturaCopia');
  const captureEnd=src.indexOf('  function guardar()',captureStart);
  vm.runInNewContext(src.slice(captureStart,captureEnd)+src.slice(start,end),ui.ctx);
  try { ui.get('c-aves').value=JSON.parse(store.getItem('gr_calc_rentabilidad'))?.['c-aves']??''; } catch {}
  return ui;
}
async function csvFixture() {
  const ui=weekly(storage());
  ui.get('nombre-lote').value='Lote ficticio';ui.get('nombre-lote').events.input();
  ui.get('exportar-semana').onclick();return ui.download().text();
}
test('CSV: exportar, importar y recargar conserva el lote si se escribió', async () => {
  const st=storage(), ui=weekly(st);
  await ui.import('importar-semana',await csvFixture());
  assert.equal(weekly(st).get('nombre-lote').value,'Lote ficticio');
  assert.match(ui.get('estado-registro').textContent,/y guardada en este navegador/);
  assert.equal(ui.windowEvents.has('beforeunload'),false);
});
for (const mode of ['write','noop']) test('CSV: '+mode+' no confirma guardado y deja descargar el lote temporal', async () => {
  const st=storage(mode), ui=weekly(st,false);
  await ui.import('importar-semana',await csvFixture());
  assert.equal(ui.get('nombre-lote').value,'Lote ficticio');
  assert.match(ui.get('estado-registro').textContent,/guardado no se ha podido confirmar/);
  assert.equal(ui.windowEvents.has('beforeunload'),true);
  ui.date('2026-12-21');
  assert.equal(ui.get('fecha-semana').value,'2026-12-14');
  assert.equal(ui.get('nombre-lote').value,'Lote ficticio');
  assert.equal(weekly(st).get('nombre-lote').value,'');
  ui.get('exportar-semana').onclick();assert.match(await ui.download().text(),/Lote ficticio/);
});
for (const [mode,stored,message] of [
  ['normal',null,/No hay datos/],['normal','{"v":1}',/No hay datos/],
  ['normal','{"v":1,"c-aves":" "}',/No hay datos/],['read',null,/No se pudo leer/]
]) test('JSON: exportación sin datos utilizables '+mode+' '+stored, () => {
  const st=storage(mode);if(stored!==null)st.setItem('gr_calc_rentabilidad',stored);
  const ui=calculator(st);ui.get('btn-exportar-calc').events.click();
  assert.equal(ui.download(),undefined);
  assert.match(ui.get('calc-copia-nota').textContent,message);
});
test('JSON: exportación/importación válida y cancelación intacta', async () => {
  const original=storage();original.setItem('gr_calc_rentabilidad','{"v":1,"c-aves":"24"}');
  const source=calculator(original);source.get('btn-exportar-calc').events.click();
  const backup=await readText(source.download());assert.equal(JSON.parse(backup)['c-aves'],'24');
  const dest=storage(), restored=calculator(dest);
  await restored.import('importar-calc',backup);
  assert.equal(JSON.parse(dest.getItem('gr_calc_rentabilidad'))['c-aves'],'24');
  assert.equal(restored.reloads(),1);
  const cancelled=calculator(original,false);
  await cancelled.import('importar-calc','{"v":1,"c-aves":"99"}');
  assert.equal(JSON.parse(original.getItem('gr_calc_rentabilidad'))['c-aves'],'24');
  assert.equal(cancelled.reloads(),0);
});
for (const mode of ['write','noop']) test('JSON: '+mode+' no recarga ni declara que el archivo es inválido', async () => {
  const ui=calculator(storage(mode));
  await ui.import('importar-calc','{"v":1,"c-aves":"24"}');
  assert.equal(ui.reloads(),0);
  assert.match(ui.get('calc-copia-nota').textContent,/No se pudo confirmar el guardado/);
});
test('JSON: copia vacía antigua no reemplaza datos', async () => {
  const st=storage();st.setItem('gr_calc_rentabilidad','{"v":1,"c-aves":"24"}');
  const ui=calculator(st);
  await ui.import('importar-calc','{"v":1}');
  assert.equal(ui.reloads(),0);
  assert.equal(JSON.parse(st.getItem('gr_calc_rentabilidad'))['c-aves'],'24');
});
