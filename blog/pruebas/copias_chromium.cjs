const assert=require('node:assert/strict');
const { spawn }=require('node:child_process');
const { createServer }=require('node:http');
const { promises: fs }=require('node:fs');
const { join,extname,resolve }=require('node:path');
const { tmpdir }=require('node:os');
const delay=ms=>new Promise(r=>setTimeout(r,ms));
// Manual regression with Node 22+, a local Chromium, and fictitious data only.
// CHROMIUM=/path/to/chromium node blog/pruebas/copias_chromium.cjs
const before=process.argv.includes('--before');
const beforeExample=process.argv.includes('--before-example');
const root=resolve(process.env.COPIAS_ROOT||join(__dirname,'../..'));
const key='gr_calc_rentabilidad', week='gr-puesta-2026-12-14';
async function until(fn){
  for(let i=0;i<100;i++) {
    const value=await fn();
    if(value)return value;
    await delay(60);
  }
  throw new Error('Tiempo agotado esperando el resultado de Chromium');
}
(async()=>{
  const profile=await fs.mkdtemp(join(tmpdir(),'gr-copias-'));
  const server=createServer(async(req,res)=>{
    try {
      const file=resolve(root,'.'+new URL(req.url,'http://localhost').pathname);
      if(!file.startsWith(root+'/'))throw new Error('ruta');
      const types={'.html':'text/html; charset=utf-8','.js':'application/javascript','.css':'text/css','.json':'application/json'};
      const data=await fs.readFile(file);
      res.writeHead(200,{'Content-Type':types[extname(file)]||'application/octet-stream','Content-Security-Policy':"default-src 'self' blob: data:; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"});
      res.end(data);
    }catch{res.writeHead(404);res.end();}
  });
  await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const origin='http://127.0.0.1:'+server.address().port;
  const child=spawn(process.env.CHROMIUM||'chromium',['--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=0','about:blank'],{stdio:['ignore','ignore','pipe']});
  let log='';
  child.stderr.on('data',x=>{log+=x;});
  const downloads=join(profile,'downloads');
  let ws;
  try {
    const endpoint=await until(async()=>log.match(/DevTools listening on ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1]);
    const tabs=await (await fetch('http://127.0.0.1:'+endpoint+'/json/list')).json();
    ws=new WebSocket(tabs.find(x=>x.type==='page').webSocketDebuggerUrl);
    await new Promise((r,j)=>{ws.addEventListener('open',r,{once:true});ws.addEventListener('error',j,{once:true});});
    let seq=0;const pending=new Map();
    ws.addEventListener('message',e=>{
      const p=JSON.parse(e.data);
      if(p.method==='Page.javascriptDialogOpening')void cmd('Page.handleJavaScriptDialog',{accept:true});
      if(!p.id)return;
      const c=pending.get(p.id);pending.delete(p.id);
      p.error?c.reject(Error(JSON.stringify(p.error))):c.resolve(p.result);
    });
    function cmd(method,params={}){
      const id=++seq;return new Promise((resolve,reject)=>{pending.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}));});
    }
    await cmd('Page.enable');await cmd('Page.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});
    await cmd('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    async function ev(expression){
      const a=await cmd('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
      if(a.exceptionDetails)throw Error(a.exceptionDetails.exception?.description??a.exceptionDetails.text);
      return a.result.value;
    }
    async function go(route,ready){
      await cmd('Page.navigate',{url:origin+'/'+route});
      await until(()=>ev('document.readyState==="complete"&&!!document.querySelector('+JSON.stringify(ready)+')').catch(()=>false));
    }
    async function readDownload(name,trigger){
      const file=join(downloads,name);
      await fs.rm(file,{force:true});await ev(trigger);
      return await until(()=>fs.readFile(file,'utf8').catch(()=>false));
    }
    async function upload(sel,text,name){
      const file=join(profile,name);await fs.writeFile(file,text);
      const {root:{nodeId}}=await cmd('DOM.getDocument');
      const f=await cmd('DOM.querySelector',{nodeId,selector:sel});
      await cmd('DOM.setFileInputFiles',{nodeId:f.nodeId,files:[file]});
    }
    await go('calculadora.html','#c-aves');
    const setCalc=n=>`{const el=document.querySelector('#c-aves');el.value='${n}';el.dispatchEvent(new Event('input',{bubbles:true}));}`;
    await ev(setCalc(24));
    await until(()=>ev(`JSON.parse(localStorage.getItem('${key}'))?.['c-aves']==='24'`));
    const file='calculadora-granja-rentable-copia.json';
    const immediate=await readDownload(file,setCalc(99)+"document.querySelector('#btn-exportar-calc').click()");
    console.log('JSON: edición 24 → 99; guardado previo 24; copia inmediata =',JSON.parse(immediate)['c-aves']);
    assert.equal(JSON.parse(immediate)['c-aves'],before?'24':'99');
    if(!before){
      await ev("Storage.prototype.setItem=function(){throw new DOMException('ficticio','QuotaExceededError')}");
      const blocked=await readDownload(file,setCalc(108)+"document.querySelector('#btn-exportar-calc').click()");
      assert.equal(JSON.parse(blocked)['c-aves'],'108');
      assert.match(await ev("document.querySelector('#calc-copia-nota').textContent"),/no se ha podido confirmar/);
      await go('calculadora.html?prueba=restaurar','#c-aves');
      await ev(setCalc(7));
      await upload('#importar-calc',immediate,'ficticio.json');
      await until(()=>ev("document.querySelector('#c-aves').value==='99'").catch(()=>false));
      const again=await readDownload(file,"document.querySelector('#btn-exportar-calc').click()");
      assert.deepEqual(JSON.parse(again),JSON.parse(immediate));
      const incompatible=JSON.stringify({...JSON.parse(immediate),'campo-ficticio-desconocido':'dato'});
      await upload('#importar-calc',incompatible,'ficticio-incompatible.json');
      await until(()=>ev("document.querySelector('#calc-copia-nota').textContent.includes('No se ha aplicado')"));
      assert.deepEqual(JSON.parse(await readDownload(file,"document.querySelector('#btn-exportar-calc').click()")),JSON.parse(immediate));
      console.log('JSON: edición sin guardado incluida y advertida; ida/vuelta conserva todos los campos y rechaza claves incompatibles');
    }
    await go('hoja-registro-puesta.html','#campos-dia input');
    const currentDate="const date=document.querySelector('#fecha-semana');date.value='2026-12-14';date.dispatchEvent(new Event('change',{bubbles:true}));";
    await ev(`(()=>{${currentDate}
      const put=(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));};
      const day=document.querySelector('#dia-registro'), fields=document.querySelectorAll('#campos-dia :is(input,select)');
      const select=d=>{day.value=d;day.dispatchEvent(new Event('change',{bubbles:true}));};
      put(document.querySelector('#nombre-lote'),'LOTE FICTICIO');
      select(0);put(fields[0],24);put(fields[1],17);put(fields[2],2);put(fields[3],1.5);put(fields[4],0.42);put(fields[5],'Sí');put(fields[6],'Texto, "con comillas"');
      select(1);put(fields[1],5);put(fields[6],'Martes');
      select(6);put(fields[1],3);put(fields[6],'Domingo');
    })()`);
    const csvFile='registro-puesta-2026-12-14.csv', exportCSV="document.querySelector('#exportar-semana').click()";
    const csv=await readDownload(csvFile,exportCSV);
    const original=await ev(`JSON.parse(localStorage.getItem('${week}'))`);
    const rows=csv.split('\r\n');
    const swapped=[rows[0],rows[2],rows[7],rows[1],...rows.slice(3,7)].join('\r\n');
    await upload('#importar-semana',swapped,'ficticio-reordenado.csv');
    await until(()=>ev("document.querySelector('#estado-registro').textContent.includes('recuperada')"));
    const fromStorage=()=>ev(`JSON.parse(localStorage.getItem('${week}'))`);
    const table=await fromStorage();
    console.log('CSV: filas reordenadas; lunes',table.days[0][1],'huevos /',table.days[0][3],'kg; martes',table.days[1][1],'huevos; domingo',table.days[6][1]);
    assert.deepEqual(table.days.slice(0,2).map(d=>d[1]),before?['5','3']:['17','5']);
    if(!before){
      assert.deepEqual(table,original);
      await go('hoja-registro-puesta.html?prueba=restaurar','#campos-dia input');
      await ev('(()=>{'+currentDate+'})()');
      assert.equal(await readDownload(csvFile,exportCSV),csv);
      const legacy=csv.replace('Inicio de semana (CSV 2)','Inicio de semana');
      await ev("document.querySelector('#estado-registro').textContent=''");
      await upload('#importar-semana',legacy,'ficticio-antiguo.csv');
      await until(()=>ev("document.querySelector('#estado-registro').textContent.includes('recuperada')"));
      assert.deepEqual(await fromStorage(),original);
      const checks=[
        ['día duplicado',[...rows.slice(0,2),rows[1],...rows.slice(3)].join('\r\n')],
        ['decimal ambiguo',csv.replace('"1.5"','"1,5"')],
        ['cabecera cambiada',csv.replace('Huevos enteros','Huevos desconocidos')],
        ['fecha que no es lunes',csv.replaceAll('2026-12-14','2026-12-15')],
        ['lote mezclado',csv.replace(rows[2],rows[2].replace('LOTE FICTICIO','OTRO LOTE FICTICIO'))],
        ['apóstrofo antiguo ambiguo',legacy.replace(/,"Martes"(?=\r\n)/,',"\u0027=nota"')],
        ['comillas sin cerrar',csv.slice(0,-1)]
      ];
      for(const [label,invalid] of checks){
        await ev("document.querySelector('#estado-registro').textContent=''");
        await upload('#importar-semana',invalid,'ficticio-invalido.csv');
        await until(()=>ev("document.querySelector('#estado-registro').textContent.includes('No se ha cambiado nada')"));
        assert.deepEqual(await fromStorage(),original,label);
        assert.equal(await readDownload(csvFile,exportCSV),csv,label);
      }
      await ev(`(()=>{const fields=document.querySelectorAll('#campos-dia :is(input,select)');
        fields[6].value="'=nota literal";fields[6].dispatchEvent(new Event('input',{bubbles:true}));})()`);
      const special=await readDownload(csvFile,exportCSV);
      assert.match(special,/"''=nota literal"/);
      await ev("document.querySelector('#estado-registro').textContent=''");
      await upload('#importar-semana',special,'ficticio-escape.csv');
      await until(()=>ev("document.querySelector('#estado-registro').textContent.includes('recuperada')"));
      assert.equal((await fromStorage()).days[0][6],"'=nota literal");
      assert.equal(await readDownload(csvFile,exportCSV),special);
      console.log('CSV: ida/vuelta idéntica, compatibilidad con CSV anterior sin ambigüedad, apóstrofo literal conservado; siete formatos inválidos rechazados sin cambiar pantalla ni almacenamiento');
    }
    if(!before){
      await go('calculadora.html?ejemplo=1&origen=ficticio&ejemplo=0#calc-form','#c-aves');
      await until(()=>ev(`document.querySelector('#c-aves').value==='100' && JSON.parse(localStorage.getItem('${key}'))?.['c-aves']==='100'`));
      const restored=beforeExample?'100':'99';
      await upload('#importar-calc','{"v":1,"c-aves":"99"}','ficticio-desde-ejemplo.json');
      await until(()=>ev(`document.readyState==='complete' && document.querySelector('#c-aves')?.value==='${restored}'`).catch(()=>false));
      await delay(420);
      const url=await ev("location.pathname+location.search+location.hash");
      assert.equal(url,beforeExample?'/calculadora.html?ejemplo=1&origen=ficticio&ejemplo=0#calc-form':'/calculadora.html?origen=ficticio&ejemplo=0#calc-form');
      assert.equal(await ev(`JSON.parse(localStorage.getItem('${key}'))['c-aves']`),restored);
      await go(url.slice(1),'#c-aves');
      assert.equal(await ev("document.querySelector('#c-aves').value"),restored);
      const fromExample=await readDownload(file,"document.querySelector('#btn-exportar-calc').click()");
      assert.equal(JSON.parse(fromExample)['c-aves'],restored);
      console.log('JSON desde ejemplo=1: copia de 99; pantalla, almacenamiento y descarga tras recargar =',restored,'URL:',url);
    }
    console.log('CHROMIUM: '+await ev('navigator.userAgent'));
  }catch(e){console.error(log.slice(-3500));throw e;}
  finally {ws?.close();child.kill();server.close();if(child.exitCode===null&&child.signalCode===null)await new Promise(r=>child.once('exit',r));await fs.rm(profile,{recursive:true,force:true});}
})().catch(e=>{console.error(e);process.exitCode=1;});

