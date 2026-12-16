"use strict";

// Una sola mutación sobre una copia limpia de los datos por prueba. Sin modificar el sitio.
const assert = require("node:assert/strict");
const validar = require("../../_fuentes/enfermedades/validar.js");
const datos = require("../../_fuentes/enfermedades/articulos.json");
const ficha = (d, id) => d.articulos.find(a => a.id === id);
const signo = (d, id) => d.sintomas.find(s => s.id === id);
let negativas = 0;

function rechazar(motivo, mutar, id = "coriza") {
  const copia = JSON.parse(JSON.stringify(datos));
  mutar(ficha(copia, id), copia);
  assert.throws(() => validar(copia), motivo, "No se rechazó " + String(mutar));
  negativas++;
}

validar(datos);
assert.equal(datos.sintomas.length, 14);
assert.deepEqual(datos.articulos.filter(a => a.estado === "borrador").map(a => a.id).sort(), [
  "acaro-rojo", "bronquitis", "coccidiosis", "coriza", "gumboro", "lombrices",
  "marek", "micoplasma", "piojos", "salmonela-ponedoras"
]);
assert.equal(datos.articulos.filter(a => a.estado === "publicada").length, 9);
const limite = JSON.parse(JSON.stringify(datos));
Object.assign(ficha(limite, "coriza"), {
  titulo: "a".repeat(60), metaTitulo: "b".repeat(60), metaDescripcion: "c".repeat(150)
});
validar(limite);

// El estado editorial no equivale a firma ni permiso de indexación clínica.
rechazar(/Indexación clínica bloqueada/, (_, d) => {d.indexacionClinica = true;});
rechazar(/Indexación clínica bloqueada/, (_, d) => {delete d.indexacionClinica;});
rechazar(/Indexación clínica bloqueada/, (_, d) => {
  d.indexacionClinica = true;
  d.revisionVeterinaria = { nombre: "Ejemplo sintético", fecha: "2026-12-16", firmado: true };
});
rechazar(/Indexación clínica bloqueada/, a => { a.indexacionClinica = true; }, "gripe-aviar");

// Relación entre campos editoriales, identidad y referencias.
rechazar(/Aviso común/, (_, d) => { d.aviso = ""; });
rechazar(/Aviso común/, (_, d) => { d.aviso = "Información general"; });
rechazar(/Id inválido/, a => { a.id = "../ejemplo"; });
rechazar(/Id repetido/, a => { a.id = "gumboro"; });
rechazar(/Id repetido/, (_, d) => { d.categorias.push(d.categorias[0]); });
rechazar(/Categoría/, a => { a.categoria = "inexistente"; });
rechazar(/Categoría/, (_, d) => { delete d.categorias[0].nota; });
rechazar(/Especie/, a => { a.poblacion = "constructor"; });
rechazar(/Etiqueta/, a => { a.etiquetas.push("desconocida"); });
rechazar(/Etiqueta/, (_, d) => { d.etiquetas.push({id:"natural", nombre:"Natural"}); });
rechazar(/etiqueta/, (_, d) => { d.etiquetas.find(e => e.id === "cuidados-de-apoyo").nombre = "Natural"; });
rechazar(/Campo antiguo/, a => { a.declaracion = false; });
rechazar(/Campo antiguo/, a => { a.natural = []; });
rechazar(/SEO/, a => { a.estado = "publicada"; });
rechazar(/SEO/, a => { a.estado = "completo"; }, "prolapso");
rechazar(/SEO/, a => { a.decisionSEO = "B"; }, "pollitos");
rechazar(/SEO/, a => { delete a.decisionSEO; });
for (const campo of ["titulo", "resumen", "metaTitulo", "metaDescripcion", "alcance", "urgencia", "personas", "notaEditorial"]) {
  rechazar(/Falta /, a => { delete a[campo]; });
}
for (const campo of ["reconocer", "contagio", "prevenir", "veterinario"]) {
  rechazar(/Contenido/, a => { a[campo] = ["Una única línea"]; });
  rechazar(/Contenido/, a => { a[campo][1] = "   "; }, "newcastle");
}
for (const [campo, n] of [["titulo",61], ["metaTitulo",61], ["metaDescripcion",151], ["tituloPagina",61]]) {
  rechazar(/60\/60\/150|Título de página/, a => { a[campo] = "a".repeat(n); });
}
rechazar(/Promesa de cobertura/, a => { a.resumen = "La ficha completa"; });
rechazar(/Promesa de cobertura/, (_, d) => { d.categorias[0].nota = "Todas las enfermedades"; });
rechazar(/Fecha de ficha/, a => { a.actualizado = "2026-02-30"; });
rechazar(/Fecha de ficha/, a => { a.fecha = "2030-01-01"; });
rechazar(/Autoría/, a => { a.notaEditorial = "Revisión veterinaria acreditada"; });
rechazar(/Autoría/, a => { a.notaEditorial = a.notaEditorial.replace("2027-06-15", "2024-06-15"); });
rechazar(/Relacionado/, a => { a.relacionados.push("desconocida"); });
rechazar(/Recurso interno/, a => { a.recursos = [{nombre:"Enlace", url:"//dominio.tld"}]; });
rechazar(/Recurso interno/, a => { a.recursos = [{nombre:"Enlace", url:"/blog/calendario-vacunas.html"}]; });
rechazar(/Imagen/, a => { a.imagenes = [{alt:""}]; });
for (const campo of ["src", "url"]) {
  rechazar(/Imagen/, a => { a.imagenes = [{alt:"Ejemplo", [campo]:"https://example.org/ejemplo.jpg"}]; });
}
rechazar(/Cuidados/, a => { a.cuidadosDeApoyo = "No es una lista"; });
rechazar(/Etiqueta y cuidados/, a => { a.cuidadosDeApoyo = []; });
rechazar(/Nivel oficial/, a => { delete a.nivelOficial; });
rechazar(/Nivel oficial/, a => { a.nivelOficial.nivel = "indeterminado"; });
for (const campo of ["texto", "fuente"]) {
  rechazar(/Nivel oficial/, a => { delete a.nivelOficial[campo]; });
}
for (const id of ["gripe-aviar", "newcastle"]) {
  rechazar(/nivel inmediato/, a => { a.nivelOficial.nivel = "lista-segun-pais"; }, id);
  rechazar(/Aviso inmediato con cuidados/, a => { a.cuidadosDeApoyo = ["Ejemplo"]; }, id);
  rechazar(/Aviso inmediato con cuidados/, a => { a.etiquetas.push("cuidados-de-apoyo"); }, id);
  rechazar(/Alarma/, a => { delete a.detallePersonas; }, id);
  rechazar(/Alarma/, a => { a.nivelOficial.texto = "Esperar"; }, id);
}
for (const id of ["gumboro", "micoplasma", "bronquitis"]) {
  rechazar(/nivel de lista/, a => { a.nivelOficial.nivel = "sin-aviso-especifico"; }, id);
}
rechazar(/Aviso por país/, a => { a.nivelOficial.texto = "Aviso"; }, "gumboro");
rechazar(/contexto local/, a => { a.nivelOficial.texto = "Aviso"; });
rechazar(/Falta la fuente/, a => { delete a.fuentes; });
for (const entrada of datos.articulos) {
  rechazar(/Falta la fuente/, a => {
    a.fuentes = [a.fuentes[0], a.fuentes.find(f => f.nombre === a.nivelOficial.fuente)];
  }, entrada.id);
}
for (const campo of ["nombre", "url", "respalda", "consultada"]) {
  rechazar(/Fuente incompleta/, a => { delete a.fuentes[0][campo]; });
}
rechazar(/Fuente incompleta/, a => { a.fuentes[0].consultada = "2026-02-30"; });
rechazar(/Fuente incompleta/, a => { a.fuentes[0].consultada = "2030-12-01"; });
rechazar(/Fuente inválida/, a => { a.fuentes[0].url = "http://example.org/test"; });
rechazar(/Fuente inválida/, a => { a.fuentes[0].url = "https://"; });
rechazar(/Fuente repetida/, a => { a.fuentes.push({...a.fuentes[0],url:a.fuentes[0].url+"#otro"}); });
rechazar(/lista oficial/, a => { a.nivelOficial.fuente = "Referencia sin enlace"; });
rechazar(/lista oficial/, a => { a.fuentes.find(f => f.nombre === a.nivelOficial.fuente).url = "https://woah.org.example.org/chapitre_oie_listed_disease"; });

// Cada signo conserva su alcance, su alarma y al menos dos fichas diferentes.
rechazar(/14 signos/, (_, d) => { d.sintomas.pop(); });
rechazar(/Id repetido/, (_, d) => { d.sintomas.push(d.sintomas[0]); });
rechazar(/Alarma incorrecta/, (_, d) => { signo(d, "escamas").alarma = true; });
for (const s of datos.sintomas) {
  rechazar(/Signo/, (_, d) => { delete signo(d, s.id).alarma; });
  rechazar(/Signo/, (_, d) => { delete signo(d, s.id).nota; });
  if (s.alarma) rechazar(/Signo/, (_, d) => { delete signo(d, s.id).textoAlarma; });
  for (const refs of [["coriza"],["coriza", "coriza"],["coriza","inexistente"]]) {
    rechazar(/Referencias del signo/, (_, d) => { signo(d, s.id).articulos = refs; });
  }
}

// Fragmentos artificiales de prueba. Nunca insertar estos términos en las fichas.
const bloqueos = {
  cantidad: ["1 mg", "1ml", "1 mcg", "1 µg", "1 UI", "1 cc", "1 cm³", "1 g", "1 gr", "1 gramo", "1,5 gramos",
    "1 mililitro", "una gota", "2 gotas", "una cucharada", "media cucharadita", "1 comprimido", "1 dosis"],
  concentración: ["1 %", "1 por ciento", "1 ppm", "1:100", "por litro", "g/l", "mg/kg", "tiempo de contacto"],
  "agua de bebida": ["1 en el agua de bebida", "agua de bebida 1"],
  retirada: ["tiempo de espera", "tiempo de retiro", "días de retiro", "tiempo de retirada", "periodo de supresión"],
  vía: ["vía oral", "vía tópica", "inyección", "intramuscular", "subcutánea", "intravenosa", "intranasal", "administrar"],
  pauta: ["duración del tratamiento", "tratamiento tres días", "durante 1 semana", "cada 1 h", "calendario vacunal", "pauta vacunal"],
  "principio activo": ["ivermectina", "ibermectina", "ivermectína", "amoxicilina", "amoxilina", "amoxisilina",
    "enrofloxacina", "enrofloxasina", "doxiciclina", "doxixiclina", "toltrazuril", "toltrasuril", "sulfadimidina",
    "sulfametazina", "sulfaquinoxalina", "amprolio", "fenbendazol", "albendazol", "levamisol", "oxitetraciclina",
    "tetraciclina", "tilosina", "florfenicol", "permetrina", "fipronil", "fluralaner", "ciprofloxacina", "colistina",
    "eritromicina", "diclazuril", "sulfadiazina", "sulfadimetoxina", "tilmicosina", "neomicina", "metronidazol",
    "sulfametoxazol", "estreptomicina", "azitromicina", "flubendazol", "iver\u200bmectina"],
  producto: ["Baytril", "Baitril", "Baycox", "Baicox", "Ivomec", "Corid", "Panacur", "Exzolt", "Tylan",
    "Terramicina", "Virkon", "Sevin", "Frontline", "Cristalmina", "Betadine", "Zotal"],
  promesa: ["cura segura", "curar", "diagnóstico seguro", "remedio infalible"]
};
for (const [motivo, entradas] of Object.entries(bloqueos)) {
  for (const fragmento of entradas) {
    try {
      rechazar(new RegExp("posible " + motivo), a => { a.prevenir.push(fragmento); });
    } catch (error) {
      throw new Error("Fallo de detección de " + motivo + " en la prueba de " + fragmento, {cause:error});
    }
  }
}
rechazar(/posible cantidad/, a => { a.fuentes[0].respalda = "1 mg"; });
rechazar(/posible cantidad/, (_, d) => { d.sintomas[0].nota = "1 mg"; });
rechazar(/posible cantidad/, a => { a.registro = ["1 mg"]; });
rechazar(/posible cantidad/, a => { a.metaDescripcion = "1 mg"; }, "gripe-aviar");
console.log("Salud · 19 fichas, 14 signos, límites válidos y " + negativas + " mutaciones rechazadas.");
