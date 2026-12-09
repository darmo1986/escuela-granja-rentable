import { secciones } from "./productos-es.js";

function nodo(tipo, clase, texto) {
  const elemento = document.createElement(tipo);
  if (clase) elemento.className = clase;
  if (texto) elemento.textContent = texto;
  return elemento;
}

function enlace(texto, destino, clase) {
  const a = nodo("a", clase, texto);
  a.href = destino;
  return a;
}

function compra(asin, titulo) {
  const a = enlace("Ver en Amazon.es", "https://www.amazon.es/dp/" + asin + "?tag=granjarenta07-21", "btn gold t-amazon");
  a.setAttribute("aria-label", "Ver en Amazon.es: " + titulo);
  a.rel = "sponsored nofollow noopener";
  a.target = "_blank";
  return a;
}

function familia(clave) {
  const slug = (clave || "").replace(/^(?:familia-|c-)/, "");
  return secciones.find(s => s.id === slug || s.categorias.includes(slug));
}

function normalizar(texto) {
  return texto.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/ponederos?|nidales?/g, "nido").replace(/\b(bebedero|comedero|incubadora|huevo|pollito|puerta)s\b/g, "$1");
}

function mostrarFicha(main) {
  const camino = main.querySelector(".crumb a[href*='/tienda/c/']");
  const categoria = camino && familia(new URL(camino.href).pathname.split("/")[3]);
  const destino = "/tienda/" + (categoria ? "#" + categoria.id : "");
  for (const a of main.querySelectorAll("a[href*='amazon.com/']")) {
    const asin = new URL(a.href).pathname.split("/")[2];
    const producto = secciones.flatMap(s => s.productos).find(p => p[0] === asin);
    a.replaceWith(producto ? compra(asin, producto[1]) : enlace(
      categoria ? "Ver alternativas en España · " + categoria.titulo : "Explorar el catálogo de Amazon España",
      destino, "btn sec"));
  }
  const aviso = main.querySelector(".t-compra");
  if (aviso && !aviso.querySelector("a[href*='amazon.es/dp/']")) {
    aviso.prepend(nodo("p", "t-nota", "Esta ficha describe el modelo del catálogo internacional. Para comprar desde España, consulta la selección local."));
  }
  main.dataset.mercado = "ES";
}

function crearSeccion(s) {
  const seccion = nodo("section", "t-seccion");
  seccion.id = s.id;
  const cabecera = nodo("header", "t-es-cabecera");
  const foto = nodo("img");
  foto.src = "/img/blog/" + s.imagen + "-800.webp";
  foto.alt = "";
  foto.width = 800;
  foto.height = 450;
  foto.loading = "lazy";
  const texto = nodo("div");
  texto.append(nodo("h2", "", s.titulo), nodo("p", "", s.consejo));
  const recursos = nodo("ul", "t-es-recursos");
  if (s.guia) {
    const guia = nodo("li");
    guia.append(enlace("Guía gratis: " + s.guia.titulo, s.guia.url));
    recursos.append(guia);
  }
  const video = nodo("li");
  const etiquetaVideo = s.videoMiembros ? "Vídeo para miembros de YouTube: " : "Ver vídeo: ";
  video.append(enlace(etiquetaVideo + s.tituloVideo, "https://www.youtube.com/watch?v=" + s.video));
  recursos.append(video);
  texto.append(recursos);
  cabecera.append(foto, texto);
  const grid = nodo("div", "t-grid");
  const tarjetas = s.productos.map(([asin, titulo, detalle]) => {
    const card = nodo("article", "t-card");
    const acciones = nodo("div", "t-acciones");
    acciones.append(compra(asin, titulo));
    if (asin === "B07G9MPCKT") {
      const figura = nodo("figure", "t-foto");
      const imagen = nodo("img");
      imagen.src = "/img/productos/puerta-de-gallinero-autoblocante-chickenguard-anti-depredadores.webp";
      imagen.alt = "Hoja de aluminio y guías de la puerta ChickenGuard";
      imagen.loading = "lazy";
      figura.append(imagen, nodo("figcaption", "", "Ilustración del modelo"));
      card.append(figura);
    }
    card.append(nodo("h3", "", titulo), nodo("p", "t-por-que", detalle), acciones);
    grid.append(card);
    return { card, palabras: normalizar([titulo, detalle, asin, s.titulo].join(" ")) };
  });
  seccion.append(cabecera, grid);
  return { seccion, tarjetas, id: s.id };
}

export function mostrar(main) {
  if (!main || main.dataset.mercado === "ES") return;
  if (location.pathname.startsWith("/tienda/p/")) {
    mostrarFicha(main);
    return;
  }

  const url = new URL(location.href);
  const ruta = url.pathname.split("/")[2] === "c" ? url.pathname.split("/")[3] : "";
  const anterior = main.querySelector("h1");
  const clave = url.searchParams.get("cat") || ruta;
  const categoria = familia(clave);
  const cabecera = nodo("header", "t-hero");
  cabecera.append(nodo("p", "kicker", "Amazon España"), nodo("h1", "", "Material para tu gallinero"),
    nodo("p", "t-lead", "Compara equipos según el tamaño de tu lote y el espacio disponible. En Amazon.es puedes consultar el precio y la entrega para tu código postal."),
    nodo("p", "t-aviso", "Como afiliado de Amazon, Granja Rentable obtiene ingresos por las compras adscritas que cumplan los requisitos aplicables."));
  if (ruta && !categoria && anterior) cabecera.append(nodo("p", "t-nota",
    "Todavía no hay una selección española para «" + anterior.textContent.trim() + "». Puedes explorar estas otras categorías."));

  const accesoGuias = nodo("p", "t-es-guias");
  accesoGuias.append(enlace("Ver guías PDF y muestras gratis", "/ebooks/"));
  accesoGuias.append(document.createTextNode(" · Los PDF se compran en Granja Rentable, no en Amazon."));
  cabecera.append(accesoGuias);

  const form = nodo("form", "t-filtros");
  form.setAttribute("role", "search");
  const etiqueta = nodo("label", "t-buscar-etq", "Buscar material");
  etiqueta.htmlFor = "es-buscar";
  const buscar = nodo("input");
  buscar.id = "es-buscar";
  buscar.type = "search";
  buscar.name = "q";
  buscar.maxLength = 120;
  buscar.placeholder = "Por ejemplo, tolva de pedal";
  buscar.value = (url.searchParams.get("q") || "").slice(0, 120);
  const grupoLabel = nodo("label", "t-buscar-etq", "Categoría");
  grupoLabel.htmlFor = "es-familia";
  const select = nodo("select");
  select.id = "es-familia";
  select.append(new Option("Todas las categorías", ""));
  for (const s of secciones) select.append(new Option(s.titulo, s.id));
  const ancla = familia(url.hash.slice(1));
  select.value = (ancla || categoria)?.id || "";
  const cuenta = nodo("p", "t-cuenta");
  cuenta.setAttribute("role", "status");
  const limpiar = nodo("button", "btn sec", "Ver todo el catálogo");
  limpiar.type = "button";
  form.append(etiqueta, buscar, grupoLabel, select, cuenta, limpiar);
  const seccionesUI = secciones.map(crearSeccion);
  const catalogo = nodo("div");
  catalogo.id = "amazon";
  catalogo.append(form, ...seccionesUI.map(s => s.seccion));
  const recursos = nodo("aside", "t-ayuda");
  recursos.append(enlace("Ebooks de Granja Rentable", "/ebooks/"), document.createTextNode(" · "),
    enlace("Merchandising de Granja Rentable", "/tienda/merchandising/"));

  function filtrar() {
    const palabras = normalizar(buscar.value).split(/\s+/).filter(p => p && !["de", "para", "el", "la", "con"].includes(p));
    let total = 0;
    for (const s of seccionesUI) {
      let visibles = 0;
      for (const {card, palabras: indice} of s.tarjetas) {
        card.hidden = Boolean(select.value && select.value !== s.id) || !palabras.every(p => indice.includes(p));
        if (!card.hidden) visibles++;
      }
      s.seccion.hidden = visibles === 0;
      total += visibles;
    }
    cuenta.textContent = total ? total + (total === 1 ? " producto" : " productos") :
      "No hay coincidencias. Prueba otra palabra o vuelve a ver todo el catálogo.";
    limpiar.hidden = !buscar.value && !select.value;
  }
  function guardarFiltros() {
    filtrar();
    const nueva = new URL(location.href);
    nueva.pathname = "/tienda/";
    nueva.hash = "";
    for (const [k, v] of [["q", buscar.value.trim()], ["cat", select.value]]) {
      if (v) nueva.searchParams.set(k, v); else nueva.searchParams.delete(k);
    }
    try { history.replaceState(null, "", nueva); } catch { /* La búsqueda también funciona sin historial. */ }
  }
  buscar.addEventListener("input", guardarFiltros);
  select.addEventListener("change", guardarFiltros);
  form.addEventListener("submit", e => { e.preventDefault(); guardarFiltros(); });
  limpiar.addEventListener("click", () => { buscar.value = ""; select.value = ""; guardarFiltros(); buscar.focus(); });
  window.addEventListener("hashchange", () => {
    select.value = familia(location.hash.slice(1))?.id || familia(new URL(location.href).searchParams.get("cat"))?.id || "";
    filtrar();
  });
  filtrar();
  const estilos = document.createElement("link");
  estilos.rel = "stylesheet";
  estilos.href = "/tienda/espana.css";
  document.head.append(estilos);
  const piezas = [main.querySelector(".crumb"), cabecera, catalogo, main.querySelector("[data-anuncios-arriba]"), recursos].filter(Boolean);
  main.replaceChildren(...piezas);
  main.dataset.mercado = "ES";
  document.title = "Material para tu gallinero en Amazon España | Granja Rentable";
  if (ancla || url.hash === "#amazon") document.getElementById(ancla?.id || "amazon")?.scrollIntoView();
}
