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

(async () => {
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
