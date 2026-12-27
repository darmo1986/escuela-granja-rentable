"use strict";
const {readFileSync}=require("node:fs");
const {join}=require("node:path");
const vm=require("node:vm");
const a=require("node:assert/strict");
const test=require("node:test");
const src=readFileSync(join(__dirname,"index.html"),"utf8").match(/<script id="caja-modelo">([\s\S]*?)<\/script>/)[1];
const {importe,proyectar}=vm.runInNewContext(src+"\n;({importe,proyectar})");
// Cifras sintéticas para probar aritmética; no son precios de mercado.
const base={initial:600,delay:1,months:12,dozens:120,price:4,feed:140,fixed:100,less:25,more:50};
test("preventa, fondo adicional y primer mes de recuperación",()=>{
 const r=proyectar(base); a.equal(r.meses[0].saldo,-840); a.equal(r.reserva,240);
 a.equal(r.neto,240); a.equal(r.recupera,5); a.equal(r.saldo,1800); a.equal(r.equilibrio,2);
});
test("menos ventas y pienso más caro no inflan la caja",()=>{
 const r=proyectar(base,true); a.equal(r.ingresos,360); a.equal(r.gastos,310);
 a.equal(r.neto,50); a.equal(r.saldo,-360); a.equal(r.reserva,310); a.equal(r.recupera,null); a.equal(r.equilibrio,3.45);
});
test("sin ventas, no hay recuperación ni precio de equilibrio",()=>{
 const r=proyectar({...base,less:100},true);
 a.equal(r.recupera,null); a.equal(r.equilibrio,null); a.equal(r.reserva,3720);
});
test("sin inversión y sin coste se evita una promesa de recuperación",()=>{
 const r=proyectar({...base,initial:0,feed:0,fixed:0,delay:0});
 a.equal(r.recupera,null); a.equal(r.reserva,0); a.equal(r.saldo,5760);
});
test("la falta de cobros en todo el horizonte no borra los gastos",()=>{
 const r=proyectar({...base,delay:12});
 a.equal(r.meses.at(-1).flujo,-240); a.equal(r.saldo,-3480); a.equal(r.reserva,2880);
});
test("cero explícito y decimales; no admite negativos ni miles",()=>{
 for(const [x,y] of [["0",0],["1,25",1.25],[" 0.5 ",.5],["",null],["-3",null],["1.000,25",null],["2e3",null],["999999999",null]]) a.equal(importe(x),y);
});

