const prefijoImagen = "/img/productos/espana/";

function tarjeta(producto, plantilla) {
  const ficha = plantilla.content.firstElementChild.cloneNode(true);
  ficha.id = "producto-" + producto.asin.toLowerCase();
  ficha.querySelector(".t-marca").textContent = producto.familia;
  ficha.querySelector("h3").textContent = producto.nombre;
  ficha.querySelector(".t-por-que").textContent = producto.detalle;
  const foto = ficha.querySelector("img");
  foto.src = prefijoImagen + producto.asin.toLowerCase() + ".webp";
  foto.alt = producto.nombre;
  const amazon = ficha.querySelector(".t-amazon");
  amazon.href = "https://www.amazon.es/dp/" + producto.asin + "?tag=granjarenta07-21";
  amazon.setAttribute("aria-label", "Ver en Amazon España: " + producto.nombre);
  const video = ficha.querySelector(".t-video");
  video.href = producto.video;
  video.textContent = producto.enlaceVideo;
  return ficha;
}

function normalizar(texto) {
  return texto.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}

function prepararBusqueda(vista, productos, tarjetas) {
  const campo = vista.querySelector('input[type="search"]');
  const aviso = vista.querySelector("[role=status]");
  const limpiar = vista.querySelector("[data-es-limpiar]");
  const palabras = productos.map(p => normalizar([p.nombre, p.familia, p.detalle, p.asin].join(" ")));
  function filtrar() {
    const terminos = normalizar(campo.value.trim()).split(/\s+/).filter(Boolean);
    let visibles = 0;
    tarjetas.forEach((elemento, i) => {
      elemento.hidden = !terminos.every(termino => palabras[i].includes(termino));
      if (!elemento.hidden) visibles++;
    });
    limpiar.hidden = !terminos.length;
    aviso.textContent = !terminos.length ? "" : visibles === 0
      ? "No hay coincidencias en la selección de España."
      : visibles === 1 ? "1 producto encontrado." : visibles + " productos encontrados.";
  }
  campo.value = (new URLSearchParams(location.search).get("q") || "").slice(0, 120);
  campo.addEventListener("input", filtrar);
  limpiar.addEventListener("click", () => { campo.value = ""; filtrar(); campo.focus(); });
  filtrar();
}

const aviso = "Como afiliado de Amazon, Granja Rentable gana comisiones por las compras que cumplan los requisitos.";

export async function preparar(main, portada) {
  if (!portada) {
    const nota = document.createElement("aside");
    nota.className = "t-amazon-aviso";
    const tipo = location.pathname.startsWith("/tienda/c/") ? "Esta categoría" : "Esta ficha";
    nota.innerHTML = `<strong>¿Compras desde España?</strong> ${tipo} pertenece al catálogo de Amazon.com. <a href="/tienda/">Ver la selección de Amazon.es</a>.`;
    return () => {
      const miga = main.querySelector(".crumb");
      if (miga) miga.after(nota); else main.prepend(nota);
      return () => nota.remove();
    };
  }

  const respuesta = await fetch(new URL("./catalogo-es.json", import.meta.url), {credentials: "omit"});
  if (!respuesta.ok) throw new Error("Catálogo español no disponible");
  const productos = await respuesta.json();
  if (!Array.isArray(productos) || !productos.length) throw new Error("Catálogo español vacío");

  const vista = main.cloneNode(false);
  vista.dataset.mercado = "ES";
  vista.innerHTML = `
    <p class="crumb"><a href="/">Inicio</a> · Tienda · España</p>
    <header class="t-hero">
      <p class="kicker">Tienda · España</p>
      <h1>Material avícola en Amazon.es</h1>
      <p class="t-lead">Elige el equipo para tu gallinero y consulta el precio y el envío a tu código postal en Amazon España.</p>
      <div data-es-banner></div>
      <p><a class="btn" href="/tienda/merchandising/">Ver merchandising de Granja Rentable →</a> <a class="btn sec" href="/ebooks/">Guías en PDF</a></p>
      <p class="t-aviso"></p>
    </header>
    <section id="amazon" aria-labelledby="es-seleccion">
      <h2 id="es-seleccion">Equipo para el gallinero</h2>
      <div class="t-filtros" role="search" aria-label="Buscar en la tienda de España">
        <div class="t-buscar"><label class="t-buscar-etq" for="es-buscar">¿Qué necesitas para tus aves?</label>
        <input id="es-buscar" type="search" maxlength="120" placeholder="Bebedero, incubadora, hueveras…" autocomplete="off"></div>
        <button type="button" class="btn sec" data-es-limpiar hidden>Ver todos los productos</button>
      </div>
      <p role="status" aria-live="polite"></p>
      <div class="t-grid"></div>
    </section>
    <template>
      <article class="t-card">
        <div class="t-marca"></div>
        <figure class="t-foto"><img width="512" height="512" loading="lazy" decoding="async" alt=""><figcaption>Ilustración del modelo generada con IA</figcaption></figure>
        <h3></h3><p class="t-por-que"></p>
        <div class="t-acciones"><a class="btn gold t-amazon" target="_blank" rel="sponsored nofollow noopener noreferrer">Ver en Amazon.es</a></div>
        <p><a class="t-video"></a></p>
      </article>
    </template>`;
  vista.querySelector(".t-aviso").textContent = aviso;
  const plantilla = vista.querySelector("template");
  const tarjetas = productos.map(producto => tarjeta(producto, plantilla));
  vista.querySelector(".t-grid").append(...tarjetas);
  tarjetas[0].querySelector("img").loading = "eager";
  plantilla.remove();
  prepararBusqueda(vista, productos, tarjetas);

  return () => {
    const banner = main.querySelector("[data-anuncios-arriba]");
    const ancla = document.createComment("banner tienda");
    if (banner) {
      banner.before(ancla);
      vista.querySelector("[data-es-banner]").replaceWith(banner);
    }
    const tituloOriginal = document.title;
    document.title = "Material avícola en Amazon España | Granja Rentable";
    const listaOriginal = [...document.head.querySelectorAll('script[type="application/ld+json"]')]
      .find(script => script.textContent.includes('"@type":"ItemList"'));
    const listaLocal = document.createElement("script");
    listaLocal.type = "application/ld+json";
    listaLocal.textContent = JSON.stringify({
      "@context": "https://schema.org", "@type": "ItemList",
      name: "Material avícola en Amazon España", numberOfItems: productos.length,
      itemListElement: tarjetas.map((ficha, i) => ({
        "@type": "ListItem", position: i + 1, name: productos[i].nombre,
        url: "https://granjarentable.com/tienda/#" + ficha.id
      }))
    });
    if (listaOriginal) listaOriginal.replaceWith(listaLocal);
    main.replaceWith(vista);
    const destino = vista.ownerDocument.getElementById(location.hash.slice(1));
    if (destino && vista.contains(destino)) destino.scrollIntoView();
    return () => {
      document.title = tituloOriginal;
      if (listaOriginal) listaLocal.replaceWith(listaOriginal);
      if (banner) ancla.replaceWith(banner);
      vista.replaceWith(main);
    };
  };
}
