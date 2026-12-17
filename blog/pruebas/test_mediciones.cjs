'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const feed = require('../../medir/desperdicio.js');
const air = require('../../medir/ventilacion.js');
const {fmt} = require('../../medir/comun.js');
const near = (a,b) => assert.ok(Math.abs(a-b) < 1e-8, a+' ≠ '+b);
const lote = {especie:'Codornices',aves:100,dias:7,inicio:1,cargas:19,resto:'1,5',descarte:1,precio:'0.70'};
const nave = {especie:'Gallinas',aves:100,escenario:'hl21',largo:10,ancho:5,alto:2,altas:true,
  entrada:2,entradaAncho:50,entradaAlto:20,entradaV:1,salida:1,salidaAncho:50,salidaAlto:20,salidaV:1};
test('Pienso: saldo inicial, recargas, descarte, consumo y proyecciones',()=>{
  const r=feed(lote);
  assert.equal(r.disponible,20);assert.equal(r.descarte,1);
  near(r.porcentaje,5);near(r.consumo,17.5);near(r.gramos,25);
  near(r.coste,0.70);near(r.mes,3);near(r.anual,36.5);
});
test('Distinto número de aves por día y cero como precio válido',()=>{
  const r=feed({...lote,especie:'Gallinas',avesDia:690,precio:0});
  near(r.gramos,17500/690);near(r.coste,0);near(r.anual,0);
});
test('Diferencia entre descarte, sobrante y un cero confirmado',()=>{
  near(feed({...lote,descarte:0}).porcentaje,0);
  near(feed({...lote,resto:0,descarte:20}).porcentaje,100);
  near(feed({...lote,inicio:0,cargas:'.3',resto:'.1',descarte:',2'}).consumo,0);
  near(feed({...lote,inicio:20,cargas:0}).consumo,17.5);
  assert.notEqual(fmt(.00002),'0');
});
test('Rechazar ceros imposibles, huecos, pesos incompatibles y formatos ambiguos',()=>{
  for (const bad of [{especie:''},{aves:0},{aves:1.1},{dias:0},{dias:-1},{dias:''},{precio:''},
    {precio:'7..2'},{precio:'1.234,00'},{precio:-1},{inicio:0,cargas:0},{resto:-1},{resto:21},
    {descarte:-1},{descarte:19},{descarte:''},{avesDia:0},{avesDia:101},{dias:1,avesDia:110}])
    assert.throws(()=>feed({...lote,...bad}),Error);
});
test('Caudales métricos de las tres filas Hy-Line para 100 gallinas',()=>{
  for(const [escenario,par] of [['hl10',[306,425]],['hl21',[510,680]],['hl32',[934,1200]]])
    air({...nave,escenario}).objetivo.forEach((v,i)=>near(v,par[i]));
  near(air({...nave,aves:10,escenario:'hl10'}).objetivo[0],30.6);
  near(air({...nave,aves:1000,escenario:'hl32'}).objetivo[1],12000);
});
test('Entradas, salidas y sección equivalente se calculan por separado',()=>{
  const r=air(nave);
  near(r.volumen,100);near(r.renovaciones[0],5.1);near(r.renovaciones[1],6.8);
  near(r.entrada.area,.2);near(r.salida.area,.1);near(r.entrada.flujo,720);near(r.salida.flujo,360);
  near(r.entrada.necesaria[0],510/3600);near(r.salida.necesaria[1],680/3600);
  near(air({...nave,salidaV:2}).salida.necesaria[1],680/7200);
});
test('Codornices: solo tasa técnica del usuario o caudal total del lote',()=>{
  // Dato de prueba sin significado zootécnico.
  const d={...nave,especie:'Codornices',peso:200,escenario:'porPeso',tasa:'3,25'};
  assert.equal(air(d).kg,20);assert.deepEqual(air(d).objetivo,[65]);
  assert.deepEqual(air({...d,escenario:'propio',objetivo:840,peso:'',tasa:''}).objetivo,[840]);
  for (const escenario of ['hl32','frio','calor']) assert.throws(()=>air({...d,escenario}),/escenario/);
  for (const tasa of ['',undefined,-2,0,'3,2.5']) assert.throws(()=>air({...d,tasa}),/tasa/);
  assert.throws(()=>air({...d,peso:''}),/peso/);
  assert.throws(()=>air({...d,especie:'Gallinas'}),/escenario/);
});
test('Confirmación de aberturas altas obligatoria incluso al declarar cero',()=>{
  for (const altas of [false,null,undefined,'true',1]) {
    assert.throws(()=>air({...nave,altas}),/altas/);
    assert.throws(()=>air({...nave,altas,entrada:0,salida:0}),/altas/);
  }
});
test('Sin medición, velocidad cero, sin aberturas y caudal técnico propio',()=>{
  const r=air({...nave,entradaV:'',salidaV:'0'});
  assert.equal(r.entrada.flujo,null);assert.equal(r.entrada.necesaria,null);
  near(r.entrada.velocidad[0],510/720);assert.equal(r.salida.flujo,0);assert.equal(r.salida.necesaria,null);
  const x=air({...nave,escenario:'propio',objetivo:840,entrada:0,salida:0});
  assert.deepEqual(x.objetivo,[840]);near(x.renovaciones[0],8.4);assert.equal(x.entrada.area,0);
});
test('No dar por válidas entradas bajas, medidas negativas o un escenario inaplicable',()=>{
  for (const bad of [{aves:0},{largo:0},{ancho:-1},{alto:''},{entrada:1.2},{entrada:-1},
    {entradaAncho:0},{salidaAlto:-1},{salidaV:-2},{altas:false},{escenario:'calor'},
    {escenario:''},{escenario:'propio',objetivo:0}]) assert.throws(()=>air({...nave,...bad}),Error);
});
test('Las dos fichas, sus cuatro descargas y enlaces internos existen sin indexación',()=>{
  const file=rel=>path.join(__dirname,'../..',rel);
  const html=arg=>fs.readFileSync(file(arg),'utf8');
  for(const slug of ['desperdicio-pienso','ventilacion-avicola']){
    const rel='medir/'+slug+'.html', body=html(rel);
    assert.match(body, /<header>.*logo-claro\.svg" alt="Granja Rentable"/);
    assert.doesNotMatch(body, /Shanaway|Pesaje del derrame en bandejas/);
    assert.ok(html('app.html').includes('href="'+rel+'"'));
    assert.ok(html('descargas/index.html').includes('href="../'+rel+'"'));
    assert.equal((body.match(/<h1>/g)||[]).length,1);
    assert.ok(body.includes('name="robots" content="noindex,follow"'));
    assert.ok(!html('sitemap.xml').includes(rel));
    for(const ext of ['pdf','xlsx']){
      const name=slug+'.'+ext;
      assert.ok(html('app.html').includes('href="descargas/'+name+'" download'));
      assert.ok(body.includes('href="../descargas/'+name+'" download'));
      assert.ok(html('descargas/index.html').includes('href="'+name+'" download'));
      const b=fs.readFileSync(file('descargas/'+name));
      assert.ok(b.length>1000);assert.equal(b.toString('ascii',0,2),ext==='pdf'?'%P':'PK');
    }
  }
});
