const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "../..");
const html = fs.readFileSync(path.join(root, "razas.html"), "utf8");
const entries = JSON.parse(html.match(/<script type="application\/json" data-comparar-datos>(.*?)<\/script>/s)[1]);
const script = fs.readFileSync(path.join(root, "js/comparar-razas.js"), "utf8");
const keys = Object.keys(entries);
const sourceDir = path.join(__dirname, "fichas");
const sourceSlugs = fs.readdirSync(sourceDir).filter(name => name.endsWith(".md")).map(name => {
  const item = fs.readFileSync(path.join(sourceDir, name), "utf8");
  const slug = item.match(/^slug:\s*["']?([a-z0-9-]+)["']?\s*$/m);
  assert(slug, "Falta slug en " + name);
  return slug[1];
}).sort();
assert.deepEqual(keys.slice().sort(), sourceSlugs, "Datos del comparador desactualizados");
const list = html.split('id="lista-fichas"')[1]?.split("<!-- razas:fin -->")[0];
assert(list, "Falta la lista de fichas");
const cards = [...list.matchAll(/<article class="raza"[^>]*>.*?<a href="razas\/([a-z0-9-]+)\.html"/gs)].map(m => m[1]).sort();
assert.deepEqual(cards, sourceSlugs, "Tarjetas de razas incompletas");
for (const id of ["primera", "segunda", "tercera"]) {
  const select = html.match(new RegExp('<select id="comparar-' + id + '"[^>]*>(.*?)</select>', 's'));
  assert(select, "Falta selector de la " + id + " raza");
  const options = [...select[1].matchAll(/<option value="([a-z0-9-]+)"/g)].map(m => m[1]).sort();
  assert.deepEqual(options, sourceSlugs, "Opciones desactualizadas: " + id);
}
const sitemap = fs.readFileSync(path.join(root, "sitemap.xml"), "utf8");
const urls = [...sitemap.matchAll(/<loc>https:\/\/granjarentable\.com\/razas\/([a-z0-9-]+)\.html<\/loc>/g)]
  .map(m => m[1]).filter(slug => slug !== "huevos-por-color").sort();
assert.deepEqual(urls, sourceSlugs, "Sitemap de razas incompleto");
const color = fs.readFileSync(path.join(root, "razas", "huevos-por-color.html"), "utf8");
const recuperadas = ["bielefelder", "bresse", "combatiente-espanol", "espanola-cara-blanca",
  "gallina-surena", "indio-gigante", "sebright", "serama"];
for (const slug of recuperadas) {
  assert(color.includes('href="' + slug + '.html"'), "Falta en la guía de colores: " + slug);
}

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
assert.equal(brRows[2].children[2].textContent,"Sin dato en la ficha");
assert(brRows[3].children.slice(1).every(cell=>cell.textContent==="Sin dato en la ficha"));
const v = setup(base+"?raza1="+fresh[0]+"#comparar-razas"); v.flush();
assert.equal(v.panel.scrolls,1); assert.equal(v.panel.open,true); assert.equal(v.selects[0].value,fresh[0]);
assert.equal(v.result.children.length,0);
const bielefelder = setup(base+"?raza1=bielefelder&raza2=marans#comparar-razas");
bielefelder.flush();
assert.equal(bielefelder.panel.open,true);
assert.equal(bielefelder.panel.scrolls,1);
assert.deepEqual(bielefelder.selects.slice(0,2).map(select => select.value), ["bielefelder","marans"]);
assert.match(bielefelder.status.textContent,/Bielefelder/);
const p = setup(base+"?raza1=leghorn&raza2=rhode-island-red&raza3=ancona#comparar-razas");
assert.equal(p.result.children[0].children[1].children[0].children.length,4);
assert.equal(p.result.children[0].children[2].children.length,7);
assert.equal(p.result.children[0].children[2].children[5].children[3].textContent,"Sin dato en la ficha");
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
  assert.equal(pairs,sourceSlugs.length * (sourceSlugs.length - 1) / 2);
  t.selects[2].value=t.selects[0].value; t.selects[2].events.change(); t.submit();
  assert.match(t.status.textContent,/distintas/); assert.equal(t.result.children.length,0);
  assert.equal(t.share.hidden,true); assert.equal(t.location.search,"");
  console.log(pairs + " parejas; fichas, selectores, colores, sitemap y enlaces comprobados");
})().catch(err => {console.error(err); process.exitCode = 1;});
