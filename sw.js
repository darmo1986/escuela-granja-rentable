/* Granja Rentable — service worker de la app instalable (PWA).
   Estrategia prudente:
   - HTML: primero la red y, si falla, la copia guardada (nunca servir
     contenido viejo pudiendo ir a la red).
   - CSS, JS e imágenes (llevan ?v= al cambiar): primero la copia guardada
     y refresco en segundo plano.
   - Solo peticiones GET del mismo origen. Los formularios (POST a Google
     Apps Script) y cualquier otro origen no se tocan.
   - No se guardan descargas (APK, PDF, XLSX) ni vídeos.
   Los datos de las apps viven en localStorage y no pasan por aquí. */
var CACHE = "gr-pwa-v3";

var NUCLEO = [
  "/",
  "/app.html",
  "/manifest.webmanifest",
  "/img/icon-192.png",
  "/img/icon-512.png",
  "/img/icon-maskable-512.png",
  "/img/apple-touch-icon.png",
  "/app-gallinas/",
  "/app-gallinas/manifest.webmanifest",
  "/app-codornices/huevos/",
  "/app-codornices/huevos/manifest.webmanifest",
  "/app-codornices/carne/",
  "/app-codornices/carne/manifest.webmanifest",
  "/calculadora.html",
  "/hoja-registro-puesta.html",
  "/calculadoras.html",
  "/manifest-calculadoras.webmanifest",
  "/css/estilo.css?v=20261214-menu",
  "/js/calculadoras.js?v=20261214-nav",
  "/js/lista.js?v=20261214-nav"
];

self.addEventListener("install", function (evento) {
  evento.waitUntil(
    caches.open(CACHE).then(function (cache) {
      /* Una a una: si una falla, las demás se guardan igual. */
      return Promise.allSettled(NUCLEO.map(function (url) { return cache.add(url); }));
    }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (evento) {
  evento.waitUntil(
    caches.keys().then(function (claves) {
      return Promise.all(claves.map(function (clave) {
        return clave === CACHE ? null : caches.delete(clave);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

function esEstatico(pathname) {
  return /\.(?:css|js|png|jpe?g|webp|svg|ico|woff2?|webmanifest)$/i.test(pathname);
}

function esDescarga(pathname) {
  return /\.(?:apk|pdf|xlsx?|zip|mp4|webm|mov)$/i.test(pathname);
}

function paginaSinConexion() {
  return new Response(
    "<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">" +
    "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">" +
    "<title>Sin conexión | Granja Rentable</title></head>" +
    "<body style=\"font-family:system-ui,sans-serif;margin:2rem;line-height:1.5\">" +
    "<h1>Sin conexión</h1><p>Ahora mismo no hay internet y esta página aún no " +
    "se había guardado en tu móvil. Las apps que ya abriste (registros de " +
    "gallinas y codornices, calculadora y hoja de puesta) sí funcionan sin " +
    "conexión. Vuelve a intentarlo cuando tengas cobertura.</p>" +
    "<p><a href=\"/app.html\">Ir a la zona de apps</a></p></body></html>",
    { status: 503, headers: { "Content-Type": "text/html; charset=utf-8" } }
  );
}

self.addEventListener("fetch", function (evento) {
  var peticion = evento.request;
  if (peticion.method !== "GET") return;
  var url = new URL(peticion.url);
  if (url.origin !== self.location.origin) return;
  if (peticion.headers.has("range")) return;
  if (esDescarga(url.pathname)) return;

  var esPagina = peticion.mode === "navigate" ||
    (peticion.headers.get("accept") || "").indexOf("text/html") !== -1;

  if (esPagina) {
    /* Red primero; la copia guardada solo si la red falla. */
    evento.respondWith(
      fetch(peticion).then(function (respuesta) {
        if (respuesta && respuesta.ok) {
          var copia = respuesta.clone();
          caches.open(CACHE).then(function (cache) { cache.put(peticion, copia); });
        }
        return respuesta;
      }).catch(function () {
        return caches.match(peticion, { ignoreSearch: true }).then(function (guardada) {
          return guardada || paginaSinConexion();
        });
      })
    );
    return;
  }

  if (esEstatico(url.pathname)) {
    /* Copia primero y refresco en segundo plano. */
    evento.respondWith(
      caches.match(peticion).then(function (guardada) {
        var refresco = fetch(peticion).then(function (respuesta) {
          if (respuesta && respuesta.ok) {
            var copia = respuesta.clone();
            caches.open(CACHE).then(function (cache) { cache.put(peticion, copia); });
          }
          return respuesta;
        }).catch(function () { return guardada; });
        return guardada || refresco;
      })
    );
  }
  /* El resto (sitemap, JSON de datos, etc.) va directo a la red, sin caché. */
});
