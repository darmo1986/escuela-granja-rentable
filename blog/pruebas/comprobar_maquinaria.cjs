'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const execFileSync = require('node:child_process').execFileSync;
const http = require('node:http');
const root = path.resolve(__dirname, '../..');
const files = {
  '/material-profesional/maquinaria-de-nave.html': ['text/html; charset=utf-8','material-profesional/maquinaria-de-nave.html'],
  '/css/estilo.css': ['text/css; charset=utf-8','css/estilo.css'],
  '/img/logo-claro.svg': ['image/svg+xml','img/logo-claro.svg'],
  '/img/favicon.svg': ['image/svg+xml','img/favicon.svg'],
};
const route = '/material-profesional/maquinaria-de-nave.html';
const html = fs.readFileSync(path.join(root, files[route][1]), 'utf8');
const targets = ['ventilacion','calefaccion','nidos','desplumadora','ficha'];
const photos=[...html.matchAll(/src="(\/img\/material-profesional\/[a-z\d-]+\.(?:webp|jpg))"/g)].map(m=>m[1]);
assert(photos.length === 4 && new Set(photos).size === photos.length);
for (const photo of photos) files[photo]=[photo.endsWith('.jpg')?'image/jpeg':'image/webp',photo.slice(1)];
const modelCount = (html.match(/<h4>/g)||[]).length;
assert.equal(modelCount,10);
assert.match(html, /1\.876,78 € \(EUR\), IVA incluido, AgriEuro España/);
assert.match(html, /549,00 € \(EUR\), IVA incluido, AgriEuro España/);
assert.match(html, /<time datetime="2026-12-16">16\/12\/2026<\/time>/);
assert.doesNotMatch(html, /€\s*2\.900|USD\s*2\.257|7\/10/);
assert.match(html, /name="robots" content="noindex,follow"/);
assert.match(html, /rel="canonical" href="https:\/\/granjarentable\.com\/material-profesional\/maquinaria-de-nave\.html"/);
assert.doesNotMatch(html, /<script\b|<form\b|amazon\./i);
for (const id of targets) {
  assert.match(html, new RegExp('href="#'+id+'"'));
  assert.equal((html.match(new RegExp('id="'+id+'"','g'))||[]).length, 1);
}
if (!process.env.PLAYWRIGHT_MODULE) {
  console.log('HTML estático: cinco anclas, noindex/canonical, modelos, fotos locales y precio fechado; sin JavaScript.');
  process.exit(0);
}
const {chromium} = require(process.env.PLAYWRIGHT_MODULE);
(async () => {
  const local = http.createServer((request,response) => {
    const item = files[new URL(request.url,'http://127.0.0.1').pathname];
    if (!item) { response.writeHead(404); response.end(); return; }
    response.writeHead(200, {'Content-Type':item[0]});
    response.end(fs.readFileSync(path.join(root,item[1])));
  });
  await new Promise(resolve => local.listen(0,'127.0.0.1',resolve));
  let browser;
  try {
    browser = await chromium.launch({executablePath:process.env.CHROMIUM || undefined,args:['--no-sandbox']});
    const origin='http://127.0.0.1:'+local.address().port;
    for (const width of [320,390,768,1366]) {
      const page = await browser.newPage({viewport:{width,height:800},javaScriptEnabled:false});
      page.setDefaultTimeout(4500);
      await page.route(/.*/, r => r.request().url().startsWith(origin) ? r.continue() : r.abort());
      const requests=[];
      page.on('response', r=>requests.push([new URL(r.url()).pathname,r.status()]));
      assert.equal((await page.goto(origin+route)).status(),200);
      assert(requests.some(([p,s])=>p==='/css/estilo.css'&&s===200));
      assert(requests.some(([p,s])=>p==='/img/logo-claro.svg'&&s===200));
      assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
      await page.keyboard.press('Tab');
      assert.equal(await page.evaluate(()=>document.activeElement.getAttribute('href')),'#contenido');
      await page.keyboard.press('Enter');
      assert.equal(await page.evaluate(()=>document.activeElement.id),'contenido');
      for (const id of targets) {
        const link=page.locator('a[href="#'+id+'"]');
        assert((await link.boundingBox()).height>=44);
        await link.focus();
        await page.keyboard.press('Enter');
        assert.equal(new URL(page.url()).hash,'#'+id);
        assert.equal(await page.evaluate(()=>document.activeElement.id),id);
      }
      assert.equal(await page.getByRole('heading',{level:4}).count(),modelCount);
      await page.evaluate(()=>document.querySelectorAll('img[loading=lazy]').forEach(x=>{x.loading='eager'}));
      for (const photo of photos) {
        const image=page.locator('img[src="'+photo+'"]');
        await page.waitForFunction(src=>[...document.images].find(x=>x.getAttribute('src')===src)?.naturalWidth>0,photo,{timeout:4500});
        const natural=await image.evaluate(img=>[img.naturalWidth,img.naturalHeight]);
        assert.deepEqual(natural,[Number(await image.getAttribute('width')),Number(await image.getAttribute('height'))]);
        assert(requests.some(([p,s])=>p===photo&&s===200));
      }
      for (const label of ['Oferta A','Oferta B']) assert(await page.getByRole('heading',{name:label}).isVisible());
      if (width===390) {
        await page.emulateMedia({media:'print'});
        assert.equal(await page.locator('main > :visible').count(),1);
        assert(await page.locator('#ficha').isVisible());
        const pdf = await page.pdf({preferCSSPageSize:true});
        const info=execFileSync('pdfinfo',['-'],{input:pdf,encoding:'utf8'});
        assert.match(info,/^Pages:\s+1$/m);
        assert.match(info,/^Page size:\s+\d+\S* x \d+\S* pts \(A4\)$/m);
        const pdfText=execFileSync('pdftotext',['-','-'],{input:pdf,encoding:'utf8'});
        for (const label of ['Oferta A','Oferta B','No contratar hasta verificar']) assert(pdfText.includes(label));
        assert(!pdfText.includes('Ventilación: compara caudal'));
        if (process.env.MACHINERY_PDF_PATH) fs.writeFileSync(process.env.MACHINERY_PDF_PATH,pdf);
      }
      await page.close();
      console.log(width+' px: sin JavaScript ni desbordamiento, marca/estilo 200, cinco anclas de teclado.');
    }
    console.log('Impresión 1×A4: ambas ofertas y último campo; se excluye el cuerpo de la guía.');
  } finally { if(browser) await browser.close(); local.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
