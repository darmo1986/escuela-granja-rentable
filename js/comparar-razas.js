/* Compara fichas editadas; no estima rendimientos ni envía datos. */
(function () {
  "use strict";
  const panel = document.querySelector("[data-comparar-razas]");
  if (!panel) return;
  const form = panel.querySelector("form");
  const first = panel.querySelector("#comparar-primera");
  const second = panel.querySelector("#comparar-segunda");
  const output = panel.querySelector("[data-comparar-resultados]");
  const status = panel.querySelector("[data-comparar-estado]");
  let data;
  try { data = JSON.parse(panel.querySelector("[data-comparar-datos]").textContent); }
  catch (error) { return; }
  function buildCard(slug) {
    const [name, origin, use, color, laying] = data[slug];
    const card = document.createElement("article");
    const heading = document.createElement("h3");
    const link = document.createElement("a");
    link.textContent = name;
    link.href = "razas/" + slug + ".html";
    heading.append(link);
    const list = document.createElement("dl");
    [[ "Origen", origin ], [ "Aptitud", use ], [ "Color del huevo", color ], [ color ? "Puesta" : "Puesta y huevo", laying ]].forEach(([label, value]) => {
      if (!value) return;
      const term = document.createElement("dt");
      term.textContent = label;
      const details = document.createElement("dd");
      details.textContent = value;
      list.append(term, details);
    });
    card.append(heading, list);
    return card;
  }
  const share = document.createElement("button");
  share.type = "button";
  share.className = "btn sec";
  share.textContent = "Copiar enlace";
  share.hidden = true;
  share.style.display = "none";
  form.querySelector("button[type=submit]").after(share);

  function valid(a, b) {
    return a !== b && Object.hasOwn(data, a) && Object.hasOwn(data, b);
  }
  function pairUrl(a, b) {
    const url = new URL(window.location.href);
    if (valid(a, b)) {
      url.searchParams.set("raza1", a);
      url.searchParams.set("raza2", b);
    } else {
      url.searchParams.delete("raza1");
      url.searchParams.delete("raza2");
    }
    return url;
  }
  function save(a, b) {
    const url = pairUrl(a, b);
    try {
      if (url.href !== window.location.href) window.history.replaceState(window.history.state, "", url.href);
    } catch (error) { /* El comparador y el enlace siguen disponibles. */ }
  }
  function reset() {
    output.replaceChildren();
    status.textContent = "";
    share.hidden = true;
    share.style.display = "none";
  }
  function render(a, b) {
    output.replaceChildren(buildCard(a), buildCard(b));
    status.textContent = "Comparando " + data[a][0] + " y " + data[b][0] + ".";
    share.hidden = false;
    share.style.removeProperty("display");
  }
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    reset();
    const a = first.value, b = second.value;
    if (!valid(a, b)) {
      status.textContent = "Elige dos razas distintas para compararlas.";
      if (a === b) second.focus();
      return;
    }
    render(a, b);
    save(a, b);
  });
  share.addEventListener("click", async function () {
    const a = first.value, b = second.value;
    if (!valid(a, b)) return;
    const url = pairUrl(a, b);
    url.hash = panel.id;
    try {
      await navigator.clipboard.writeText(url.href);
      status.textContent = "Enlace de la comparación copiado.";
    } catch (error) {
      window.prompt("Copia el enlace de la comparación:", url.href);
    }
  });
  function changed() {
    reset();
    save("", "");
  }
  first.addEventListener("change", changed);
  second.addEventListener("change", changed);
  panel.hidden = false;
  function openFromLink() {
    if (window.location.hash !== "#" + panel.id) return;
    panel.open = true;
    window.requestAnimationFrame(function () {
      if (window.location.hash === "#" + panel.id) panel.scrollIntoView({ block: "start" });
    });
  }
  function restore() {
    const params = new URL(window.location.href).searchParams;
    const a = params.get("raza1"), b = params.get("raza2");
    reset();
    if (a && b && valid(a, b)) {
      first.value = a;
      second.value = b;
      panel.open = true;
      render(a, b);
    }
  }
  window.addEventListener("hashchange", openFromLink);
  window.addEventListener("popstate", restore);
  restore();
  openFromLink();
})();
