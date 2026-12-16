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
  '/img/logo-oscuro.svg': ['image/svg+xml','img/logo-oscuro.svg'],
  '/img/favicon.svg': ['image/svg+xml','img/favicon.svg'],
};
const route = '/material-profesional/maquinaria-de-nave.html';
const html = fs.readFileSync(path.join(root, files[route][1]), 'utf8');
const targets = ['ventilacion','calefaccion','acta-clima','nidos','desplumadora','ficha'];
const photos=[...html.matchAll(/src="(\/img\/material-profesional\/[a-z\d-]+\.(?:webp|jpg))"/g)].map(m=>m[1]);
assert(photos.length === 4 && new Set(photos).size === photos.length);
for (const photo of photos) files[photo]=[photo.endsWith('.jpg')?'image/jpeg':'image/webp',photo.slice(1)];
const modelCount = (html.match(/<h4>/g)||[]).length;
assert.equal(modelCount,12);
assert.equal((html.match(/<h1>/g)||[]).length,1);
assert.equal((html.match(/<h4>/g)||[]).length,(html.match(/class="eq-model"/g)||[]).length);
assert.doesNotMatch(html,/suysegala\.com|em50_manual_usemaintenance_en2\.pdf/);
const sources = [
  ['Exafan EX50-1','38.600 m³/h a 0 Pa','exafan.com/sites/'],
  ['Munters Euroemme EM50','1.860 W','https://www.climatecontrolairtreatment.com/emea/wp-content/uploads/sites/climatecontrol/2025/08/EM50-52-PS-EN-202508.pdf#page=2'],
  ['ERMAF GP70','GP0702100','resideo.com/'],
  ['Roxell Siroc Pure 80','73,2 kW','https://www.roxell.com/sites/default/files/roxell/TD_Siroc%20Pure_EN.pdf#page=1'],
  ['Big Dutchman Colony 2+ Standard','EggTrax','bigdutchmanusa.com/'],
  ['Big Dutchman Relax 2','reproductoras','cdn.bigdutchman.com/'],
  ['Marel D8','500 a 1.000 pollos por hora','jbtmarel.com/'],
  ['Featherman Gamebird','codorniz','feathermanequipment.com/shop/'],
  ['River Systems Cylindra 9900','excluye codornices','riversystems.it/es/'],
  ['River Systems Cylindra Basica 9920','excluye codornices','riversystems.it/en/'],
  ['Plucker.eu DIT 80','15 kg','plucker.eu/product/'],
  ['River Systems Piumina Standard 24','0,25 kW','riversystems.it/en/']
];
const cards = [...html.matchAll(/<div class="eq-model">([\s\S]+?)<\/div>/g)].map(m=>m[1]);
for (const [model,spec,source] of sources) {
  const match=cards.filter(card=>card.includes('<h4>'+model));
  assert.equal(match.length,1,model);
  assert(match[0].includes(spec) && match[0].includes(source),model);
}
const fan=cards.find(card=>card.includes('<h4>Munters Euroemme EM50'));
for (const field of ['EM50 Belt 1.5','1.270 mm','50 Pa','1,5 hp (1,1 kW)','400 V y 50 Hz','EM50 ErP','EM50 E-line',
                     'https://www.climatecontrolairtreatment.com/emea/en/products/air-outlet/exhaust-fans/munters-euroemme-em/']) {
  assert(fan.includes(field),'EM50 · '+field);
}
assert.doesNotMatch(fan, /33.800|42.400|38.400/);
assert.match(html, /Ejemplo de cálculo con datos ficticios/);
const heater=cards.find(card=>card.includes('<h4>Roxell Siroc Pure 80'));
for (const field of ['80 kW de carga nominal','7.500 m³/h','870 W']) {
  assert(heater.includes(field),'Siroc Pure 80 · '+field);
}
const examples = [
  [100*(40000-32000)/40000,'20 % menos'],
  [100*(9/180-4/200),'3 puntos porcentuales'],
  [(110-10)/(90/60),'66,7 canales por hora']
];
for (const [value,result] of examples) {
  assert.equal(Math.round(value*10)/10,parseFloat(result.replace(',','.')));
  assert(html.includes(result),result);
}
const credits=[
  ['ventiladores-nave-janet-guynn.webp','Janet Guynn','Poultry_House_Fans.jpg','publicdomain/zero/1.0/'],
  ['calefactor-lance-cheung.jpg','Lance Cheung','5647673996','licenses/by-nd/2.0/'],
  ['cinta-huevos-farm-transparency.webp','Farm Transparency Project','5726569ccd5ca5edd006','licenses/by/4.0/'],
  ['desplumadora-anna-frodesiak.webp','Anna Frodesiak','Poultry_plucking_machine_01.jpg','publicdomain/zero/1.0/']
];
const figures=[...html.matchAll(/<figure class="eq-photo">([\s\S]+?)<\/figure>/g)].map(m=>m[1]);
for (const [file,author,source,licence] of credits) {
  const photo=figures.find(x=>x.includes(file));
  assert(photo && photo.includes(author) && photo.includes(source) && photo.includes('creativecommons.org/'+licence),file);
  assert(fs.existsSync(path.join(root,'img/material-profesional',file)),file);
}
// El JPEG con licencia BY-ND debe conservar los bytes recibidos.
const jpeg = fs.readFileSync(path.join(root,'img/material-profesional/calefactor-lance-cheung.jpg'));
assert.equal(require('node:crypto').createHash('sha256').update(jpeg).digest('hex'),
  '047d2d7481d1a0e8007f4385fdc42f6b05ba635048f0721c8ee1498651caa4ca');
const amounts=cards.filter(c=>c.includes('€'));
assert.equal(amounts.length,5);
for (const [model,price,details] of [
  ['Gamebird','2.460,00 USD','agotada'], ['DIT 80','2.900,00 €','impuestos y portes']
]) {
  const card = cards.find(c => c.includes(model));
  assert(card.includes(price) && card.includes(details) && card.includes('datetime="2026-12-16"'),model);
}
const nidos = html.split('<section id="nidos"')[1].split('</section>')[0];
for (const dato of ['36-03-7947','83-11-5729','0,55 kW','2,6 m/min','JCYLP1009','150–480 USD por pieza',
                    'made-in-china.com/product/','goldenest1987.com/','datetime="2026-12-16"','no corresponde a los nidos Big Dutchman']) {
  assert(nidos.includes(dato), dato);
}
for (const card of cards.filter(c=>c.includes('<h4>Big Dutchman'))) assert.doesNotMatch(card,/USD|€/);

for (const [model,code,price,shop,url,condition] of [
  ['Exafan EX50-1','FAB05030062','769,51 € (EUR), IVA incluido','Berclima · España','https://www.berclima.net/ventilador-gran-caudal-exafan-ex50-1cv','6 aspas malla'],
  ['ERMAF GP70','GP0702100','2.228,92 € (EUR)','Hodowca · Polonia','https://sklep.hodowca.agro.pl/en_GB/p/Ermaf-GP70-kW-gas-heater/585','1.812,13 € netos']
]) {
  const card=amounts.find(card=>card.includes('<h4>'+model));
  const evidence=card?.match(/<p class="eq-evidence">(.+?)<\/p>/)?.[1];
  for (const field of [code,price,'href="'+url+'">'+shop+'</a>',condition,'<time datetime="2026-12-16">16/12/2026</time>']) {
    assert(evidence?.includes(field),model+' · '+field);
  }
}
assert.match(html,/No se han incorporado fotografías de los doce modelos concretos/);
const experience=html.match(/<aside class="eq-note" aria-labelledby="experiencia-gamebird">([\s\S]+?)<\/aside>/)?.[1];
for (const field of ['Head Farm Steward','Chism Heritage Farm','No consta que se tratara de la PLUCKER-PG actual','ni que la prueba se hiciera con codornices']) {
  assert(experience?.includes(field),field);
}
for (const article of ['04/18/featherman-initial-thoughts/','04/22/featherman-product-review/']) {
  assert(experience?.includes('href="https://chismheritagefarm.com/2012/'+article+'"'),article);
}
for (const [model,price,url] of [['9900','1.876,78 €','-p-42547.html'],['148/1-2','549,00 €','-p-42386.html']]) {
  const offer=amounts.find(card=>card.includes(model));
  assert(offer && offer.includes(price) && offer.includes(url) && offer.includes('2026-12-16'),model);
  assert(html.includes('<td>'+price+'</td>'),price);
}
assert.match(html, /1\.876,78 € \(EUR\), IVA incluido, AgriEuro España/);
assert.match(html, /549,00 € \(EUR\), IVA incluido, AgriEuro España/);
assert.match(html, /<time datetime="2026-12-16">16\/12\/2026<\/time>/);
assert.doesNotMatch(html, /€\s*2\.900|USD\s*2\.257|7\/10/);
// Debe estar presente la carcasa de Granja Rentable antes y después de generar.
for (const token of ['<header class="top">', '<nav id="site-nav"', 'class="brand-mark"',
  '<footer class="foot">', '<!-- menu:inicio -->', '<!-- menu:fin -->',
  '<!-- pie-sitio:inicio -->', '<!-- pie-sitio:fin -->', '<h1>', 'name="robots"', 'rel="canonical"']) {
  assert.equal(html.split(token).length,2,token);
}
assert.match(html, /name="robots" content="noindex,follow"/);
assert.doesNotMatch(html, /class="eq-bar"/);
assert.match(html, /<body data-root="\.\.\/">/);
assert(!fs.readFileSync(path.join(root,'sitemap.xml'),'utf8').includes(route));
assert(!fs.readFileSync(path.join(root,'guias.html'),'utf8').includes(route.slice(1)));
const scripts = [...html.matchAll(/<script\b[^>]*\bsrc="([^"?]+)[^"]*"/g)].map(m=>m[1]);
assert.deepEqual(scripts,['../js/boot.js','../js/config.js','../js/app.js','../js/site.js']);
assert(html.indexOf('../js/boot.js') < html.indexOf('</head>'));
const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1];
assert(main?.includes('href="/guias.html"'));
assert.doesNotMatch(main, /amazon\.|adsbygoogle|data-publicidad|data-adsterra|afiliados\.html/i);

assert.match(html, /rel="canonical" href="https:\/\/granjarentable\.com\/material-profesional\/maquinaria-de-nave\.html"/);
assert.doesNotMatch(main, /<script\b|<form\b/i);
assert.equal((html.match(/<script\b/g)||[]).length,4);
for (const id of targets) {
  assert.match(html, new RegExp('href="#'+id+'"'));
  assert.equal((html.match(new RegExp('id="'+id+'"','g'))||[]).length, 1);
}
if (!process.env.PLAYWRIGHT_MODULE) {
  console.log('HTML estático con menú global, seis anclas, noindex, doce modelos, cuatro fotos con crédito, siete referencias de precio fechadas y experiencia histórica atribuida.');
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
      assert.equal(await page.locator('#site-nav').count(),1);
      assert.equal(await page.locator('.brand-mark img:visible').count(),1);
      assert.equal(await page.locator('footer.foot').count(),1);
      // El evento de teclado puede terminar antes de que Chrome confirme la
      // navegación interna. Exigir tanto el fragmento como el foco reales.
      async function comprobarSalto(id) {
        const destino = origin+route+'#'+id;
        await Promise.all([
          page.waitForURL(destino,{waitUntil:'commit',timeout:4500}),
          page.keyboard.press('Enter')
        ]);
        await page.locator('#'+id+':focus').waitFor({state:'attached'});
        assert.equal(new URL(page.url()).hash,'#'+id);
        assert.equal(await page.evaluate(()=>document.activeElement.id),id);
      }
      await page.keyboard.press('Tab');
      assert.equal(await page.evaluate(()=>document.activeElement.getAttribute('href')),'#contenido');
      await comprobarSalto('contenido');
      for (let vuelta=0; vuelta<3; vuelta++) {
        for (const id of targets) {
          const link=page.locator('a[href="#'+id+'"]');
          assert((await link.boundingBox()).height>=44);
          await link.focus();
          await comprobarSalto(id);
        }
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
        assert.equal(await page.locator('body > :visible').count(),1);
        assert.equal(await page.locator('main > :visible').count(),1);
        assert.equal(await page.locator('header.top:visible, footer.foot:visible').count(),0);
        assert(await page.locator('#ficha').isVisible());
        const pdf = await page.pdf({preferCSSPageSize:true});
        const info=execFileSync('pdfinfo',['-'],{input:pdf,encoding:'utf8'});
        assert.match(info,/^Pages:\s+1$/m);
        assert.match(info,/^Page size:\s+\d+\S* x \d+\S* pts \(A4\)$/m);
        const pdfText=execFileSync('pdftotext',['-','-'],{input:pdf,encoding:'utf8'});
        for (const label of ['Oferta A','Oferta B','No contratar hasta verificar']) assert(pdfText.includes(label));
        assert(pdfText.includes('Coste instalado'));
        assert(!pdfText.includes('Ventilación a la presión'));
        assert(!pdfText.includes('Guías prácticas') && !pdfText.includes('Configurar cookies'));
        if (process.env.MACHINERY_PDF_PATH) fs.writeFileSync(process.env.MACHINERY_PDF_PATH,pdf);
      }
      await page.close();
      console.log(width+' px: sin JavaScript ni desbordamiento, marca/estilo 200, seis anclas de teclado en tres rondas.');
    }
    console.log('Impresión 1×A4: ambas ofertas y último campo; se excluye el cuerpo de la guía.');
  } finally { if(browser) await browser.close(); local.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
