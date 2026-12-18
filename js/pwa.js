/* Granja Rentable — registro del service worker y botón «Instala la app».
   Lo carga el generador en todas las páginas. Sin dependencias. */
(function () {
  "use strict";

  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").catch(function () {
        /* Sin service worker la web funciona igual; solo no se instala. */
      });
    });
  }

  /* Si ya se abrió como app instalada, el aviso no hace falta. */
  var instalada = window.matchMedia("(display-mode: standalone)").matches ||
    window.navigator.standalone === true;
  if (instalada) {
    var bloques = document.querySelectorAll("[data-instalar-bloque]");
    for (var i = 0; i < bloques.length; i++) bloques[i].hidden = true;
    return;
  }

  var avisoGuardado = null;

  function instrucciones() {
    var ua = window.navigator.userAgent || "";
    var esIOS = /iphone|ipad|ipod/i.test(ua) ||
      (/macintosh/i.test(ua) && "ontouchend" in document);
    if (esIOS) {
      return "En tu iPhone o iPad: toca el botón Compartir de Safari y " +
        "después «Añadir a pantalla de inicio». La app quedará con su " +
        "icono, gratis y sin pasar por ninguna tienda.";
    }
    if (/android/i.test(ua)) {
      return "En tu móvil: abre el menú ⋮ de Chrome y toca «Instalar app» " +
        "(en algunos navegadores se llama «Añadir a pantalla de inicio»). " +
        "Es gratis y no ocupa casi nada.";
    }
    return "En el ordenador: pulsa el icono de instalación que aparece " +
      "a la derecha de la barra de direcciones de Chrome o Edge.";
  }

  window.addEventListener("beforeinstallprompt", function (evento) {
    evento.preventDefault();
    avisoGuardado = evento;
  });

  window.addEventListener("appinstalled", function () {
    avisoGuardado = null;
    var ayudas = document.querySelectorAll("[data-instalar-ayuda]");
    for (var i = 0; i < ayudas.length; i++) {
      ayudas[i].hidden = false;
      ayudas[i].textContent = "¡Listo! La app ya está instalada en tu pantalla de inicio.";
    }
  });

  document.addEventListener("click", function (evento) {
    var boton = evento.target.closest("[data-instalar-app]");
    if (!boton) return;
    var bloque = boton.closest("[data-instalar-bloque]") || document;
    var ayuda = bloque.querySelector("[data-instalar-ayuda]");
    if (avisoGuardado) {
      avisoGuardado.prompt();
      avisoGuardado.userChoice.then(function () { avisoGuardado = null; });
      return;
    }
    if (ayuda) {
      ayuda.hidden = false;
      ayuda.textContent = instrucciones();
    }
  });
})();
