"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const { EVENTOS, crearContador, crearMedidor } = require("./prototipo.cjs");

test("solo cuenta la ficha real en pantalla, una vez por ficha/documento", () => {
  const contador = crearContador();
  const m = crearMedidor(contador.sumar);
  for (const v of [0.1, "0.8", Infinity, NaN, 5]) m.verFicha("pienso-hacer", v);
  m.verFicha("no-es-una-ficha", 0.9);
  assert.equal(contador.resumen().ebook_ficha_vista, 0);
  m.verFicha("pienso-hacer", 0.5);
  m.verFicha("pienso-hacer", 1);
  m.verFicha("pienso-hacer", 0);
  m.verFicha("pienso-hacer", 0.8);
  m.verFicha("grillos", 0.9);
  assert.equal(contador.resumen().ebook_ficha_vista, 2);
});

test("abrir la muestra cuenta una vez; cerrar y reabrir no infla el conteo", () => {
  const c = crearContador();
  const m = crearMedidor(c.sumar);
  m.abrirMuestra("pienso-elegir", false);
  m.abrirMuestra("pienso-elegir", "true");
  assert.equal(c.resumen().ebook_muestra_abierta, 0);
  for (const abierto of [true, true, false, true]) m.abrirMuestra("pienso-elegir", abierto);
  m.abrirMuestra("pienso-hacer", true);
  assert.equal(c.resumen().ebook_muestra_abierta, 2);
});

test("sin intento aceptado o ebook disponible no hay evento; reintento real sí", () => {
  const c = crearContador();
  const m = crearMedidor(c.sumar);
  const intento = {};
  m.inicioPago("pienso-hacer", null);
  m.inicioPago("grillos", intento);
  assert.equal(c.resumen().ebook_pago_iniciado, 0);
  m.inicioPago("pienso-hacer", intento);
  m.inicioPago("pienso-hacer", intento);
  assert.equal(c.resumen().ebook_pago_iniciado, 1);
  m.inicioPago("pienso-hacer", {});
  assert.equal(c.resumen().ebook_pago_iniciado, 2);
});

test("solo el enlace de comercio externo, una vez por activación", () => {
  const c = crearContador();
  const m = crearMedidor(c.sumar);
  const click = {};
  m.salirATienda(click, false);
  m.salirATienda(click, "sí");
  assert.equal(c.resumen().tienda_clic_saliente, 0);
  m.salirATienda(click, true);
  m.salirATienda(click, true);
  m.salirATienda({}, true);
  assert.equal(c.resumen().tienda_clic_saliente, 2);
});

test("el sumador solo recibe cuatro nombres fijos; no claves ni datos de acción", () => {
  const recibidos = [];
  const m = crearMedidor((...args) => recibidos.push(args));
  m.verFicha("pienso-elegir", 1);
  m.abrirMuestra("pienso-elegir", true);
  m.inicioPago("pienso-elegir", { propiedadNoRegistrable: "prueba-local" });
  m.salirATienda({ destinoNoRegistrable: "prueba-local" }, true);
  assert.deepEqual(recibidos, EVENTOS.map(nombre => [nombre]));
  const c = crearContador();
  c.sumar("venta");
  assert.deepEqual(Object.keys(c.resumen()), EVENTOS);
  assert.equal(Object.values(c.resumen()).reduce((x, y) => x + y, 0), 0);
});

test("fallos síncronos, rechazos y esperas no frenan una navegación", async () => {
  const fallos = [
    () => { throw new Error("contador no disponible"); },
    () => Promise.reject(new Error("contador no disponible")),
    () => new Promise(() => {}),
  ];
  for (const fallo of fallos) {
    let reportes = 0;
    const m = crearMedidor(() => { reportes += 1; return fallo(); });
    const intento = {};
    let continuaciones = 0;
    assert.equal(m.inicioPago("pienso-hacer", intento), undefined);
    m.inicioPago("pienso-hacer", intento); // Sin reintento de registro tras el fallo.
    const salida = {
      defaultPrevented: false,
      preventDefault() { this.defaultPrevented = true; },
    };
    assert.equal(m.salirATienda(salida, true), undefined);
    m.salirATienda(salida, true);
    if (!salida.defaultPrevented) continuaciones += 1;
    assert.equal(continuaciones, 1);
    assert.equal(reportes, 2);
  }
  await new Promise(resolve => setImmediate(resolve));
});

test("el checkout real en una VM sigue su flujo con un contador rechazado", async () => {
  const fs = require("node:fs");
  const path = require("node:path");
  const vm = require("node:vm");
  const html = fs.readFileSync(path.join(__dirname, "../../ebooks/index.html"), "utf8");
  const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
  const guardia = "pagoEnCurso = true;";
  assert.equal(script.split(guardia).length, 2, "localizar la frontera real del intento");
  // Solo aquí, en una copia de memoria: no se instrumenta la web real.
  const instrumentado = script.replace(guardia, guardia + "\nmedidor.inicioPago(clave, {});");
  const clave = "pienso-hacer";
  const caja = {
    checked: false, getAttribute: () => clave,
    addEventListener(tipo, fn) { this[tipo] = fn; },
  };
  const boton = {
    disabled: true, getAttribute: () => clave,
    addEventListener(tipo, fn) { this[tipo] = fn; },
  };
  const mensaje = { textContent: "" };
  const peticiones = [];
  const location = { search: "", href: "" };
  const eventos = [];
  const medidor = crearMedidor(evento => {
    eventos.push(evento);
    return Promise.reject(new Error("registro fuera de servicio"));
  });
  vm.runInNewContext(instrumentado, {
    medidor, URLSearchParams, Date,
    document: {
      querySelectorAll(s) {
        return [s === "[data-ebook-check]" ? caja : s === "[data-stripe-mensaje]" ? mensaje : boton];
      },
      querySelector(s) {
        return s.includes("data-ebook-check") ? caja : s.includes("data-stripe-ebook") ? boton : mensaje;
      },
    },
    window: { location, addEventListener() {} },
    localStorage: { setItem() {} }, sessionStorage: { setItem() {} },
    fetch(_url, opciones) {
      return new Promise((resolve, reject) => {
        peticiones.push({ datos: JSON.parse(opciones.body), resolve, reject });
      });
    },
  });
  boton.click();
  assert.equal(peticiones.length, 0);
  assert.deepEqual(eventos, []);
  caja.checked = true;
  caja.change();
  boton.click();
  boton.click();
  assert.equal(peticiones.length, 1);
  assert.deepEqual(eventos, ["ebook_pago_iniciado"]);
  peticiones[0].reject(new Error("fallo de pago simulado"));
  await new Promise(resolve => setImmediate(resolve));
  boton.click();
  assert.equal(peticiones[1].datos.accion, "crear");
  assert.equal(peticiones.length, 2);
  assert.deepEqual(eventos, ["ebook_pago_iniciado", "ebook_pago_iniciado"]);
  const url = "https://checkout.example.invalid/prueba";
  peticiones[1].resolve({ json: async () => ({ url }) });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(location.href, url);
});
