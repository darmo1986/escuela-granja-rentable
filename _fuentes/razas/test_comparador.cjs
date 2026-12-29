const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "../..");
const html = fs.readFileSync(path.join(root, "razas.html"), "utf8");
const entries = JSON.parse(html.match(/<script type="application\/json" data-comparar-datos>(.*?)<\/script>/s)[1]);
const script = fs.readFileSync(path.join(root, "js/comparar-razas.js"), "utf8");
const keys = Object.keys(entries);
assert.equal(keys.length, 61);
const fresh = ["gallina-empordanesa", "gallina-extremena-azul", "valenciana-chulilla"];
for (const slug of fresh) {
  assert(entries[slug][3]);
  assert.match(entries[slug][5], /Gallo:.*Gallina:/);
  const page = fs.readFileSync(path.join(root, "razas", slug + ".html"), "utf8");
  assert(page.includes('rel="canonical" href="https://granjarentable.com/razas/' + slug + '.html"'));
  assert(page.includes("?raza1=" + slug + "#comparar-razas"));
  assert(page.includes('www.mapa.gob.es'));
}
assert.match(entries[fresh[1]][3], /Marrón claro/);
assert.match(fs.readFileSync(path.join(root, "razas/valenciana-chulilla.html"), "utf8"), /<figcaption>Ilustración:/);

function setup(url = "https://granjarentable.com/razas.html") {
  const handlers = {}, jobs = [];
  function el() {
    return { value: "", children: [], events: {}, focus() {this.focused = true;},
      addEventListener(event, fn) { this.events[event] = fn; },
      append(...items) {this.children.push(...items);},
      replaceChildren(...items) {this.children = items;} };
  }
  const selects = [el(), el(), el()], result = el(), share = el(), status = el(), form = el();
  const selectors = {"form":form, "#comparar-primera":selects[0], "#comparar-segunda":selects[1], "#comparar-tercera":selects[2],
    "[data-comparar-resultados]":result, "[data-comparar-estado]":status, "[data-comparar-copiar]":share,
    "[data-comparar-datos]":{textContent:JSON.stringify(entries)}};
  const location = new URL(url);
  const panel = {id:"comparar-razas", open:false, scrolls:0, scrollIntoView(){this.scrolls++;}, querySelector:s=>selectors[s]};
  const window = {location, history:{state:null, replaceState(_state,_title,href){location.href=href;}},
    addEventListener:(name,fn)=>handlers[name]=fn, requestAnimationFrame:fn=>jobs.push(fn)};
  let copied;
  vm.runInNewContext(script,{URL,window,navigator:{clipboard:{writeText:async url=>{copied=url;}}},
    document:{querySelector:()=>panel,createElement:el}});
  return {selects, result, share, status, form, panel, location, handlers,
    copied:()=>copied, flush:()=>jobs.splice(0).forEach(fn=>fn()), submit:()=>form.events.submit({preventDefault(){}})};
}
const base = "https://granjarentable.com/razas.html";
const br = setup(base+"?raza1=canela-preta&raza2=caneluda-do-catole&raza3=peloco#comparar-razas");
const brRows = br.result.children[0].children[2].children;
assert.equal(brRows[2].children[2].textContent,"Sin dato en esta tabla");
assert(brRows[3].children.slice(1).every(cell=>cell.textContent==="Sin dato en esta tabla"));
const v = setup(base+"?raza1="+fresh[0]+"#comparar-razas"); v.flush();
assert.equal(v.panel.scrolls,1); assert.equal(v.panel.open,true); assert.equal(v.selects[0].value,fresh[0]);
assert.equal(v.result.children.length,0);
const p = setup(base+"?raza1=leghorn&raza2=rhode-island-red&raza3=ancona#comparar-razas");
assert.equal(p.result.children[0].children[1].children[0].children.length,4);
assert.equal(p.result.children[0].children[2].children.length,7);
assert.equal(p.result.children[0].children[2].children[5].children[3].textContent,"Sin dato en esta tabla");
assert.equal(p.share.hidden,false);
(async () => {
  await p.share.events.click();
  assert.equal(p.copied(), base+"?raza1=leghorn&raza2=rhode-island-red&raza3=ancona#comparar-razas");
  const t = setup();
  let pairs = 0;
  for (let i=0;i<keys.length;i++) for (let j=i+1;j<keys.length;j++) {
    t.selects[0].value=keys[i]; t.selects[1].value=keys[j]; t.submit();
    assert.equal(t.result.children[0].children[1].children[0].children.length,3); pairs++;
  }
  assert.equal(pairs,1830);
  t.selects[2].value=t.selects[0].value; t.selects[2].events.change(); t.submit();
  assert.match(t.status.textContent,/distintas/); assert.equal(t.result.children.length,0);
  assert.equal(t.share.hidden,true); assert.equal(t.location.search,"");
  console.log("1.830 parejas, selección triple, pesos por sexo, datos ausentes y enlaces comprobados");
})().catch(err => {console.error(err); process.exitCode = 1;});
