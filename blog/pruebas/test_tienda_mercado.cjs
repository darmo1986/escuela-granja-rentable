const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const root = path.resolve(__dirname, "../..");
const fuente = fs.readFileSync(path.join(root, "tienda/tienda.js"), "utf8");
const cargar = 'const tienda = await import("/tienda/espana.js");';
assert.ok(fuente.includes(cargar));
const prueba = fuente.replace(cargar, "const tienda = moduloDePrueba;");

async function comprobar(ruta, traza, activa, consultas = 1) {
  let peticiones = 0, vistas = 0;
  const contexto = {
    document: {querySelector: () => null, querySelectorAll: () => []},
    location: {hostname: "granjarentable.com", pathname: ruta, search: "?pais=ES"},
    navigator: {language: "es-ES"}, window: {addEventListener() {}},
    AbortController, setTimeout, clearTimeout,
    fetch: async (url, opciones) => {
      peticiones++;
      assert.equal(url, "/cdn-cgi/trace");
      assert.equal(opciones.cache, "no-store");
      if (traza instanceof Error) throw traza;
      return {ok: true, text: async () => traza};
    },
    moduloDePrueba: {mostrar() { vistas++; }},
  };
  await vm.runInNewContext(prueba, contexto);
  assert.equal(peticiones, consultas);
  assert.equal(vistas, activa ? 1 : 0);
}

function comprobarGuiasLocales() {
  const leer = nombre => fs.readFileSync(path.join(root, "tienda", nombre), "utf8");
  const modulo = leer("productos-es.js").replace("export const", "const");
  const interfaz = leer("espana.js").replace(/^import .*?;\n/, "").replace("export function", "function");
  const document = {createElement: tag => ({
    tag, children: [], append(...hijos) { this.children.push(...hijos); },
    setAttribute() {},
  })};
  const filas = vm.runInNewContext(modulo + "\n" + interfaz + `
    secciones.map(s => {
      const ui = crearSeccion(s).seccion;
      return {
        video: s.video, id: s.id,
        recursos: ui.children[0].children[1].children[2].children.map(li => li.children[0]),
        compras: ui.children[1].children.flatMap(card => card.children.at(-1).children),
      };
    });
  `, {document});
  assert.equal(filas.length, 5);
  const destinos = new Set();
  for (const fila of filas) {
    const [guia, video] = fila.recursos;
    assert.equal(fila.recursos.length, 2);
    assert.match(guia.textContent, /^Guía gratis: /);
    assert.match(guia.href, /^\/blog\/[a-z0-9-]+\.html$/);
    assert.ok(fs.existsSync(path.join(root, guia.href.slice(1))), guia.href);
    destinos.add(guia.href);
    assert.equal(video.href, "https://www.youtube.com/watch?v=" + fila.video);
    assert.equal(video.textContent.startsWith("Vídeo para miembros"), fila.id === "cria");
  }
  assert.equal(destinos.size, 5);
  const compras = filas.flatMap(fila => fila.compras.map(a => a.href));
  assert.equal(compras.length, 22);
  assert.equal(new Set(compras).size, 22);
  for (const url of compras) assert.match(url, /^https:\/\/www\.amazon\.es\/dp\/[A-Z0-9]{10}\?tag=granjarenta07-21$/);
}

(async () => {
  comprobarGuiasLocales();
  const local = "h=granjarentable.com\nloc=ES\n";
  for (const ruta of ["/tienda/", "/tienda/index.html", "/tienda/p/modelo/", "/tienda/c/comederos/"]) {
    await comprobar(ruta, local, true);
  }
  for (const respuesta of ["loc=ES", "h=otro.es\nloc=ES", "h=granjarentable.com\nloc=MX",
    local + "loc=US", "", "<html>404</html>", new Error("sin conexión")]) {
    await comprobar("/tienda/", respuesta, false);
  }
  for (const ruta of ["/ebooks/", "/tienda/merchandising/"]) await comprobar(ruta, local, false, 0);
  console.log("El catálogo local solo se carga con el país ES del mismo dominio.");
})().catch(error => { console.error(error); process.exitCode = 1; });
