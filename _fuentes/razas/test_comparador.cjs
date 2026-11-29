const assert=require('node:assert/strict'),vm=require('node:vm');
const fs=require("node:fs"),path=require("node:path"),root=path.resolve(__dirname,"../..");
const html=fs.readFileSync(path.join(root,"razas.html"),"utf8");
const entries=JSON.parse(html.match(/<script type="application\/json" data-comparar-datos>(.*?)<\/script>/s)[1]);
const script=fs.readFileSync(path.join(root,"js/comparar-razas.js"),"utf8");
const changed=["cornish","cubalaya","delaware","euskal-oiloa","galina-de-mos","penedesenca","utrerana"];
assert.equal(Object.keys(entries).length,47);
for(const key of Object.keys(entries)){if(changed.includes(key)){assert(entries[key][3]);assert(entries[key][4]);}}
function setup(hash){
  const handlers={},pages={},jobs=[];
  function el(){return {children:[],listeners:{},style:{removeProperty(prop){delete this[prop];}},hidden:false,focus(){},addEventListener(e,f){this.listeners[e]=f},append(...items){this.children.push(...items)},replaceChildren(...items){this.children=items},after(node){this.next=node}};}
  const submit=el();
  const form={addEventListener:(e,f)=>handlers[e]=f,querySelector:(sel)=>sel==='button[type=submit]'?submit:null};
  const selects=[el(),el()],result=el(),status=el();
  const location={href:'https://granjarentable.com/razas.html',hash};
  const panel={id:'comparar-razas',open:false,hidden:true,scrolls:0,scrollIntoView(){this.scrolls++},querySelector:s=>({'form':form,'#comparar-primera':selects[0],'#comparar-segunda':selects[1],'[data-comparar-resultados]':result,'[data-comparar-estado]':status,'[data-comparar-datos]':{textContent:JSON.stringify(entries)}})[s]};
  const window={location,history:{state:null,replaceState(_state,_title,url){location.href=String(url);}},addEventListener:(e,f)=>pages[e]=f,requestAnimationFrame:f=>jobs.push(f),prompt(){return '';}};
  vm.runInNewContext(script,{URL,window,navigator:{clipboard:{writeText:async()=>{}}},document:{querySelector:()=>panel,createElement:el}});
  return {panel,window,handlers,pages,selects,result,flush:()=>jobs.splice(0).forEach(f=>f())};
}
const v=setup('#comparar-razas');assert.equal(v.panel.hidden,false);assert.equal(v.panel.open,true);v.flush();assert.equal(v.panel.scrolls,1);
const t=setup('');assert(!t.panel.open);t.window.location.hash='#comparar-razas';t.pages.hashchange();assert(t.panel.open);t.flush();assert.equal(t.panel.scrolls,1);
let pairs=0; let keys=Object.keys(entries);
for(let i=0;i<keys.length;i++)for(let j=i+1;j<keys.length;j++){t.selects[0].value=keys[i];t.selects[1].value=keys[j];t.handlers.submit({preventDefault(){}}); assert.equal(t.result.children.length,2); if(changed.includes(keys[i])){const vals=t.result.children[0].children[1].children.map(x=>x.textContent);assert(vals.includes("Color del huevo")); assert(vals.includes("Puesta"));}pairs++;}
assert.equal(pairs,1081);console.log("1081 parejas y enlaces directos");
