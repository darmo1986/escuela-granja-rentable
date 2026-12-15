"use strict";

// Prototipo interno, sin red. El estado solo vive durante este documento.
const EVENTOS = Object.freeze([
  "ebook_ficha_vista",
  "ebook_muestra_abierta",
  "ebook_pago_iniciado",
  "tienda_clic_saliente",
]);
const EBOOKS = new Set([
  "pienso-hacer", "pienso-elegir", "guia-empezar", "alimenta-ponedoras",
  "gallinaza-compostaje", "libro-seguimiento-granja", "enfermedades-gallinas",
  "grillos", "mosca-soldado", "gusanos", "plantas-proteicas",
]);
const ACTIVOS = new Set([...EBOOKS].slice(0, 7));

function crearContador() {
  const conteos = Object.fromEntries(EVENTOS.map(evento => [evento, 0]));
  return {
    sumar(evento) {
      if (EVENTOS.includes(evento)) conteos[evento] += 1;
    },
    resumen() {
      return { ...conteos };
    },
  };
}

function crearMedidor(sumar) {
  const vistas = new Set();
  const muestras = new Set();
  const intentos = new WeakSet();
  const salidas = new WeakSet();

  function contarUnaVez(vistos, marca, evento) {
    if (vistos.has(marca)) return;
    vistos.add(marca);
    // No se devuelve ni se espera la promesa. Una escritura fallida no se
    // reintenta en este hito: un timeout no distingue fallo de commit.
    try {
      Promise.resolve(sumar(evento)).catch(() => {});
    } catch (_) {}
  }

  return {
    verFicha(clave, fraccionVisible) {
      if (EBOOKS.has(clave) && Number.isFinite(fraccionVisible)
          && fraccionVisible >= 0.5 && fraccionVisible <= 1) {
        contarUnaVez(vistas, clave, "ebook_ficha_vista");
      }
    },
    abrirMuestra(clave, abierta) {
      if (EBOOKS.has(clave) && abierta === true) {
        contarUnaVez(muestras, clave, "ebook_muestra_abierta");
      }
    },
    inicioPago(clave, intentoAceptado) {
      // Solo al pasar consentimiento/bloqueo de concurrencia y crear un intento.
      if (ACTIVOS.has(clave) && intentoAceptado && typeof intentoAceptado === "object") {
        contarUnaVez(intentos, intentoAceptado, "ebook_pago_iniciado");
      }
    },
    salirATienda(activacion, esCompraExternaDelCatalogo) {
      if (activacion && typeof activacion === "object" && esCompraExternaDelCatalogo === true) {
        contarUnaVez(salidas, activacion, "tienda_clic_saliente");
      }
    },
  };
}

module.exports = { EVENTOS, crearContador, crearMedidor };
