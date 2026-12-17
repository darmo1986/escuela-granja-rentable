const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const events={},input={value:'',addEventListener(k,f){events[k]=f;},focus(){this.focused=true;}},clear={addEventListener(k,f){this.click=f;}},status={},empty={};
const cards=['Gallos: convivencia y reproducción','Cuidados de codornices','Negocios con gallinas'].map(textContent=>({textContent,hidden:false}));
const w={addEventListener(k,f){events[k]=f;}};
const location={href:'https://granjarentable.com/guias.html?pais=MX&q=codornices#contenido'};
const history={state:{keep:1},replaceState(state,title,url){this.state=state;location.href=url;}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../../js/guias.js'),'utf8'),{window:w,URL,location,history,document:{getElementById:id=>id==='buscar-guia'?input:id==='resultado-guias'?status:empty,querySelector:()=>clear,querySelectorAll:()=>cards}});
assert.deepEqual(cards.map(c=>c.hidden),[true,false,true]);assert.equal(status.textContent,'1 guía disponible');
input.value='GALLOS, reproducción';events.input();assert.deepEqual(cards.map(c=>c.hidden),[false,true,true]);
assert.equal(new URL(location.href).searchParams.get('pais'),'MX');assert.equal(new URL(location.href).hash,'#contenido');assert.equal(history.state.keep,1);
clear.click();assert(cards.every(c=>!c.hidden));assert.equal(new URL(location.href).searchParams.has('q'),false);assert(input.focused);
location.href='https://granjarentable.com/guias.html?q=negocios';events.popstate();assert.deepEqual(cards.map(c=>c.hidden),[true,true,false]);
history.replaceState=()=>{throw Error('blocked');};input.value='inexistente';events.input();assert.equal(empty.hidden,false);
console.log('OK: biblioteca, tildes y puntuación, búsqueda compartida, historial, limpiar y URL bloqueada.');
const root=path.join(__dirname,'../..');
const library=fs.readFileSync(path.join(root,'guias.html'),'utf8');
const links=[...library.matchAll(/data-guide href="([^"]+)"/g)].map(m=>m[1]);
assert.equal(links.length,new Set(links).size);
assert(library.includes(links.length+' guías disponibles'));
assert(links.includes('enfermedades.html'));
const salud=fs.readFileSync(path.join(root,'enfermedades.html'),'utf8');
assert(salud.includes('href="enfermedades/parte-observacion-lote.html"'));
assert(fs.existsSync(path.join(root,'enfermedades/parte-observacion-lote.html')));
// Maquinaria es accesible desde Guías, pero queda fuera del sitemap y del índice del blog.
const maquinaria='material-profesional/maquinaria-avicola-profesional.html';
assert(links.includes(maquinaria));
assert(!library.includes('Equipos · 1 de 10'));
const ficha=fs.readFileSync(path.join(root,maquinaria),'utf8');
assert(ficha.includes('name="robots" content="noindex,follow"'));
assert(ficha.includes('rel="canonical" href="https://granjarentable.com/'+maquinaria+'"'));
assert(ficha.includes('href="/guias.html"'));
for (const file of ['sitemap.xml','blog/index.html']){
  assert(!fs.readFileSync(path.join(root,file),'utf8').includes(maquinaria),file);
}

for (const name of ['forraje-hidroponico-gallinas','margen-docena-recogida-reparto','conversion-alimenticia-pollos-engorde']){
  assert(links.includes('blog/'+name+'.html'));
  assert(fs.readdirSync(path.join(root,'_articulos')).some(f=>f.endsWith('-'+name+'.md')));
}
for (const [file,id] of [['calculadoras.html','coste-docena'],['app.html','registro-pollos'],['razas.html','comparar-razas']]){
  assert(library.includes('href="'+file+'#'+id+'"'));
  assert(fs.readFileSync(path.join(root,file),'utf8').includes('id="'+id+'"'));
}
