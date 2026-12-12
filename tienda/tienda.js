(function () {
  "use strict";
  var caja = document.querySelector("[data-t-buscar]");
  var cards = document.querySelectorAll("[data-t-card]");
  if (!caja || !cards.length) return;
  var chips = document.querySelectorAll("[data-t-filtro]");
  var categoria = document.querySelector("[data-t-categoria]");
  var vacio = document.querySelector("[data-t-vacio]");
  var cuenta = document.querySelector("[data-t-cuenta]");
  var limpiar = document.querySelector("[data-t-limpiar]");
  var ampliar = document.querySelector("[data-t-ampliar]");
  var formulario = document.querySelector("[data-t-form]");
  var listado = document.querySelector("[data-t-listado]");
  var estado = listado && listado.querySelector("[data-t-estado]");
  var total = listado ? Number(listado.dataset.tTotal) : cards.length;
  var pendiente = null;
  var cargado = !listado;
  var filtro = "todas";
  var limite = 24;
  var paso = 24;
  var botonMas = document.createElement("button");
  botonMas.type = "button";
  botonMas.className = "btn sec t-mas-productos";
  botonMas.textContent = "Mostrar 24 productos más";
  botonMas.hidden = true;
  var contenedorMas = document.createElement("div");
  contenedorMas.className = "t-paginacion";
  contenedorMas.style.cssText = "text-align:center;margin:2rem auto";
  contenedorMas.setAttribute("role", "navigation");
  contenedorMas.setAttribute("aria-label", "Explorar más productos");
  contenedorMas.appendChild(botonMas);
  var volverFiltros = document.createElement("button");
  volverFiltros.type = "button";
  volverFiltros.className = "btn sec t-volver-filtros";
  volverFiltros.textContent = "Volver al buscador";
  volverFiltros.hidden = true;
  volverFiltros.style.marginLeft = ".5rem";
  contenedorMas.appendChild(volverFiltros);
  volverFiltros.addEventListener("click", function () {
    if (formulario) formulario.scrollIntoView({ behavior: "smooth", block: "start" });
    caja.focus({ preventScroll: true });
  });
  var bloques = document.querySelectorAll("[data-t-bloque]");
  var ultimo = bloques.length ? bloques[bloques.length - 1] : cards[cards.length - 1];
  if (ultimo && ultimo.parentNode) ultimo.parentNode.insertBefore(contenedorMas, ultimo.nextSibling);
  botonMas.addEventListener("click", function () {
    if (pendiente) return;
    if (cargado) { limite += paso; aplicar(false); return; }
    var limiteAnterior = limite;
    cargarListado().then(function (ok) {
      if (!ok) return;
      if (limite === limiteAnterior && filtro === "todas" && !caja.value.trim()) limite += paso;
      aplicar(false);
    });
  });
  var equivalencias = {
    ponedero: "nidal", ponederos: "nidal", nido: "nidal", nidos: "nidal", nidales: "nidal",
    bebederos: "bebedero", comederos: "comedero", gallinas: "gallina", gallos: "gallo",
    pollitos: "pollito", pollos: "pollo", huevos: "huevo", incubadoras: "incubadora",
    ovoscopios: "ovoscopio", lamparas: "lampara", placas: "placa", puertas: "puerta",
    automaticas: "automatico", automatica: "automatico", automaticos: "automatico",
    termometros: "termometro", higrometros: "higrometro", termohigrometros: "termohigrometro",
    criadoras: "criadora", bombillas: "bombilla", perchas: "percha",
    ratones: "raton", ratas: "rata", jaulas: "jaula", mallas: "malla", vallas: "valla",
    tolva: "comedero", tolvas: "comedero", comederas: "comedero",
    bebedera: "bebedero", bebederas: "bebedero", ponederas: "nidal"
  };
  var vacias = ["de", "del", "la", "el", "los", "las", "para", "con", "y", "en", "un", "una"];
  function palabras(texto) {
    return texto.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .split(/[^a-z0-9]+/).filter(function (p) { return p && vacias.indexOf(p) === -1; })
      .map(function (p) { return equivalencias[p] || p; });
  }
  function indexar(card) {
    return { card: card, texto: palabras(card.getAttribute("data-q") || "").join(" "),
      categoria: card.getAttribute("data-cat") || "", familia: "familia-" + card.getAttribute("data-sec") };
  }
  var indice = Array.from(cards).map(indexar);
  function cargarListado() {
    if (cargado) return Promise.resolve(true);
    if (pendiente) return pendiente;
    estado.textContent = "Cargando el catálogo completo…";
    estado.hidden = false;
    var control = new AbortController();
    var tiempo = setTimeout(function () { control.abort(); }, 12000);
    pendiente = fetch(listado.dataset.tListado, { credentials: "same-origin", mode: "same-origin", signal: control.signal })
      .then(function (respuesta) {
        if (!respuesta.ok) throw new Error("Listado no disponible");
        return respuesta.json();
      }).then(function (datos) {
        if (!listado.isConnected) return false; // La tienda por IP ya cambió de mercado.
        var secciones = [];
        var nuevas = [];
        Object.keys(datos).forEach(function (id) {
          var bloque = document.getElementById(id);
          var rejilla = bloque && bloque.matches("[data-t-bloque]") && bloque.querySelector(".t-grid");
          if (!rejilla || typeof datos[id] !== "string") throw new Error("Sección no válida");
          var plantilla = document.createElement("template");
          plantilla.innerHTML = datos[id];
          var tarjetas = Array.from(plantilla.content.children);
          if (!tarjetas.length || tarjetas.some(function (card) {
            return !card.matches("[data-t-card]") || card.dataset.sec !== id;
          })) throw new Error("Tarjetas no válidas");
          tarjetas.forEach(function (card) { card.hidden = true; });
          nuevas.push.apply(nuevas, tarjetas);
          secciones.push([rejilla, plantilla.content]);
        });
        if (indice.length + nuevas.length !== total) throw new Error("Listado incompleto");
        nuevas.forEach(function (card) { indice.push(indexar(card)); });
        secciones.forEach(function (parte) { parte[0].appendChild(parte[1]); });
        cargado = true;
        document.dispatchEvent(new CustomEvent("tienda:tarjetas", { detail: nuevas }));
        estado.hidden = true;
        aplicar(false);
        return true;
      }).catch(function () {
        estado.textContent = "No se pudo cargar el catálogo completo. Pulsa Buscar o Mostrar más para reintentar, o abre una categoría.";
        return false;
      }).finally(function () {
        clearTimeout(tiempo);
        pendiente = null;
      });
    return pendiente;
  }
  function sincronizar() {
    chips.forEach(function (chip) {
      chip.setAttribute("aria-pressed", chip.getAttribute("data-t-filtro") === filtro ? "true" : "false");
    });
    if (categoria) categoria.value = filtro;
  }
  function guardar() {
    try {
      var url = new URL(window.location.href);
      var q = caja.value.trim().slice(0, 120);
      // Después de cambiar el filtro, el enlace compartido debe abrir los resultados actuales.
      if (filtroPorAncla(url.hash) && filtroPorAncla(url.hash) !== filtro) url.hash = "amazon";
      if (q) url.searchParams.set("q", q); else url.searchParams.delete("q");
      if (filtro !== "todas") url.searchParams.set("cat", filtro); else url.searchParams.delete("cat");
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) { /* La búsqueda sigue funcionando si el navegador bloquea el historial. */ }
  }
  function aplicar(guardarEstado) {
    var consulta = palabras(caja.value.slice(0, 120));
    if (!cargado && (filtro !== "todas" || consulta.length)) {
      sincronizar();
      if (guardarEstado) guardar();
      if (vacio) vacio.hidden = true;
      if (cuenta) cuenta.textContent = "";
      bloques.forEach(function (bloque) { bloque.hidden = true; });
      cargarListado();
      return;
    }
    var n = 0;
    var visibles = 0;
    indice.forEach(function (item) {
      var ok = (filtro === "todas" || item.categoria === filtro || item.familia === filtro) && consulta.every(function (p) {
        return item.texto.indexOf(p) !== -1;
      });
      if (ok) n += 1;
      var mostrar = ok && visibles < limite;
      item.card.hidden = !mostrar;
      if (mostrar) visibles += 1;
    });
    document.querySelectorAll("[data-t-bloque]").forEach(function (bloque) {
      bloque.hidden = !bloque.querySelector("[data-t-card]:not([hidden])");
    });
    if (!cargado) n = total;
    if (vacio) vacio.hidden = n !== 0;
    botonMas.hidden = n <= limite;
    volverFiltros.hidden = n <= paso;
    botonMas.textContent = "Mostrar " + Math.min(paso, Math.max(0, n - limite)) + " productos más";
    if (ampliar) ampliar.hidden = filtro === "todas";
    if (cuenta) cuenta.textContent = visibles + " visibles de " + n + " resultados (" + total + " productos en total)";
    sincronizar();
    if (guardarEstado) guardar();
  }
  caja.addEventListener("input", function () { limite = paso; aplicar(true); });
  if (formulario) formulario.addEventListener("submit", function (ev) { ev.preventDefault(); aplicar(true); });
  if (categoria) categoria.addEventListener("change", function () { filtro = categoria.value; limite = paso; aplicar(true); });
  if (limpiar) limpiar.addEventListener("click", function () {
    caja.value = "";
    filtro = "todas";
    limite = paso;
    aplicar(true);
    caja.focus();
  });
  if (ampliar) ampliar.addEventListener("click", function () { filtro = "todas"; limite = paso; aplicar(true); caja.focus(); });
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () { filtro = chip.getAttribute("data-t-filtro") || "todas"; limite = paso; aplicar(true); });
  });
  function opcionValida(valor) {
    return categoria && Array.from(categoria.options).some(function (o) { return o.value === valor; });
  }
  function filtroPorAncla(hash) {
    if (!hash) return "";
    var id = hash.slice(1);
    var valor = id.startsWith("c-") ? id.slice(2) : "familia-" + id;
    return opcionValida(valor) ? valor : "";
  }
  function leerRuta(inicial) {
    var url = new URL(window.location.href);
    var ancla = filtroPorAncla(url.hash);
    var solicitada = url.searchParams.get("cat");
    // Si alguien escribió mientras llegaba este script, no se borra su texto.
    if (inicial !== true || !caja.value) caja.value = (url.searchParams.get("q") || "").slice(0, 120);
    filtro = ancla || (opcionValida(solicitada) ? solicitada : "todas");
    limite = paso;
    aplicar(false);
    if (ancla) {
      var desplazar = function () {
        if (location.hash !== url.hash) return;
        var destino = document.getElementById(url.hash.slice(1));
        if (destino && !destino.hidden) destino.scrollIntoView();
      };
      if (pendiente) pendiente.then(function (ok) { if (ok) desplazar(); });
      else desplazar();
    }
  }
  window.addEventListener("hashchange", leerRuta);
  leerRuta(true);
})();

// El país elegido en el menú, el idioma y los parámetros de la URL no deciden el mercado de la tienda.
(async function tiendaSegunIP() {
  if (typeof location === "undefined" || !/^\/tienda\/(?:index\.html|[cp]\/[^/]+\/(?:index\.html)?)?$/.test(location.pathname)) return;
  if (typeof fetch !== "function" || typeof AbortController !== "function") return;
  window.addEventListener("pageshow", evento => {
    if (evento.persisted) location.reload();
  });
  const control = new AbortController();
  const temporizador = setTimeout(() => control.abort(), 3500);
  try {
    const respuesta = await fetch("/cdn-cgi/trace", {
      credentials: "omit", cache: "no-store", mode: "same-origin", redirect: "error",
      referrerPolicy: "no-referrer", signal: control.signal
    });
    if (!respuesta.ok) return;
    const campos = (await respuesta.text()).trim().split(/\r?\n/);
    if (!campos.includes("h=" + location.hostname) ||
        campos.filter(linea => linea.startsWith("loc=")).join() !== "loc=ES") return;
    const tienda = await import("/tienda/espana.js");
    tienda.mostrar(document.querySelector("main#contenido"));
  } catch {
    // Si falla la detección o la carga, el catálogo estático sigue disponible.
  } finally {
    clearTimeout(temporizador);
  }
})();
