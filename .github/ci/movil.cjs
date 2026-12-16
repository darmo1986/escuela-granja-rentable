'use strict';
// Navegación sin salida a Internet. Los únicos recursos se leen de la salida de Jekyll.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const cp = require('node:child_process');
const {chromium} = require(process.env.PLAYWRIGHT_MODULE);
const root = fs.realpathSync('_site');
const origin = 'http://127.0.0.1:8127';
const urls = ['/blog/', '/blog/cuidados-codornices.html', '/normativa-avicola/', '/enfermedades.html',
  '/datos-del-lote/', '/zona-academica-avicola/'];
for (const d of ['material-profesional','granja-avicola-escalas']) {
  for (const f of fs.readdirSync(path.join(root,d))) if (f.endsWith('.html')) urls.push('/'+d+'/'+f);
}
const widths = [320,390,768,1366];
const registros=[];
const mime = {'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript',
  '.webp':'image/webp','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.png':'image/png'};
async function local(route) {
  const u = new URL(route.request().url());
  if (u.origin !== origin || route.request().method()!=='GET') return route.abort();
  const pathname = decodeURIComponent(u.pathname) + (u.pathname.endsWith('/')?'index.html':'');
  const f = path.resolve(root, '.'+pathname);
  if (!f.startsWith(root+path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) return route.fulfill({status:404});
  return route.fulfill({path:f, contentType:mime[path.extname(f)]||'application/octet-stream'});
}
async function impresion(page,ruta) {
  const esperado = {'/enfermedades.html':['Parte para el veterinario','Seguimiento acordado','Codorniz japonesa'],
    '/datos-del-lote/':['Ficha de datos del lote','Especie y destino'],
    '/zona-academica-avicola/':['Revisión de un indicador','Fecha de segunda revisión']}[ruta];
  if (!esperado) return;
  if (ruta==='/enfermedades.html') await page.goto(origin+ruta+'#hoja-recinto');
  const pdf = await page.pdf({format:'A4', preferCSSPageSize:true, printBackground:true});
  const read = (tool,args) => cp.execFileSync(tool,args,{input:pdf,encoding:'utf8'});
  const info=read('pdfinfo',['-']);
  const contenido=read('pdftotext',['-','-']).replace(/\s+/gu,' ');
  const paginas = Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
  console.log('Vista A4', ruta,paginas,'página(s)', contenido.slice(0,90),contenido.slice(-70));
  for (const s of esperado) assert(contenido.includes(s),ruta+' falta '+s);
  assert.match(info,/^Page size:.*\(A4\)/m);
  assert.equal(paginas,1,ruta);
  registros.push({impresion:ruta,paginas});
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM});
  try {
    console.log('Motor de prueba',browser.version());
    for(const js of [true,false]){
      const ctx=await browser.newContext({javaScriptEnabled:js,serviceWorkers:'block',locale:'es-ES'});
      await ctx.route('**/*',local);
      const page=await ctx.newPage();
      page.setDefaultTimeout(5000);
      for(const ruta of urls){
        await page.setViewportSize({width:320,height:820});
        await page.goto(origin+ruta,{waitUntil:'load'});
        assert.equal(await page.locator('h1').count(),1,ruta);
        for(const width of widths){
          await page.setViewportSize({width,height:820});
          const doc = await page.evaluate(async()=>{
            await document.fonts.ready;
            return [innerWidth,document.documentElement.scrollWidth];
          });
          assert.equal(doc[0],width);
          assert(doc[1]<=width,JSON.stringify({ruta,js,width,doc}));
          registros.push({ruta,js,width,ancho:doc[1]});
        }
        await page.setViewportSize({width:390,height:820});
        if(ruta==='/normativa-avicola/'){
          assert.equal(await page.locator('#lista-paises a').count(),13);
          if(js){
            await page.fill('#buscar-pais','ecu');
            assert.deepEqual(await page.locator('#lista-paises a:visible').allTextContents(),['Ecuador']);
          }
          await page.locator('#lista-paises a[href="#ecuador"]').click();
          assert.equal(new URL(page.url()).hash,'#ecuador');
        }
        if(!js)continue;
        if(ruta==='/datos-del-lote/'){
          await page.selectOption('#especie-tanda','gallina');
          await page.click('#ejemplo-tanda');
          const informe=await page.textContent('#informe-tanda');
          for (const x of ['84','60','90','sin dato']) assert(informe.includes(x));
          await page.selectOption('#especie-tanda','japonesa');
          assert(await page.locator('#cierre-tanda input').evaluateAll(xs=>xs.every(x=>!x.value)));
        }
        if(ruta==='/zona-academica-avicola/'){
          await page.click('#cobertura-ejemplo');
          assert.match(await page.textContent('#cobertura-resultado'),/12 a 32/);
        }
        if(ruta==='/blog/'){
          await page.selectOption('[data-blog-filtro="especies"]','Codornices');
          assert(await page.locator('[data-blog-resultados] a').count()>0);
          await page.click('[data-blog-limpiar]');
          assert(await page.locator('[data-blog-listado]').isVisible());
        }
      }
      console.log(urls.length,'rutas × 4 anchos, JS',js);
      if(js)for(const ruta of urls.slice(3,6)){
        await page.goto(origin+ruta);
        await impresion(page,ruta);
      }
      await ctx.close();
    }
  } finally{
    await browser.close();
    fs.writeFileSync(process.env.RUNNER_TEMP+'/verificacion-ci/lectura-movil.json',JSON.stringify(registros,null,2));
  }
})().catch(err=>{console.error(err);process.exitCode=1;});
