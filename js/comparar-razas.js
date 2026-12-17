/* Compara fichas editadas. No estima rendimientos ni envía datos. */
(function () {
  "use strict";
  const panel = document.querySelector("[data-comparar-razas]");
  if (!panel) return;
  const form = panel.querySelector("form");
  const fields = ["primera", "segunda", "tercera"].map(id => panel.querySelector("#comparar-" + id));
  const output = panel.querySelector("[data-comparar-resultados]");
  const hint = panel.querySelector("[data-comparar-aviso]");
  const status = panel.querySelector("[data-comparar-estado]");
  const share = panel.querySelector("[data-comparar-copiar]");
  const params = ["raza1", "raza2", "raza3"];
  const labels = ["Origen", "Aptitud", "Color del huevo", "Puesta", "Peso adulto", "Carácter", "Clima"];
  let data;
  try { data = JSON.parse(panel.querySelector("[data-comparar-datos]").textContent); }
  catch (error) { return; }
  const known = slug => Object.hasOwn(data, slug);
  const valid = ([a, b, c]) => known(a) && known(b) && a !== b && (!c || (known(c) && c !== a && c !== b));
  let shown = [];

  function node(tag, value) {
    const element = document.createElement(tag);
    if (value) element.textContent = value;
    return element;
  }
  function urlFor(slugs) {
    const url = new URL(window.location.href);
    params.forEach((key, index) => {
      if (known(slugs[index])) url.searchParams.set(key, slugs[index]);
      else url.searchParams.delete(key);
    });
    return url;
  }
  function save(slugs) {
    const url = urlFor(slugs);
    try {
      if (url.href !== window.location.href) window.history.replaceState(window.history.state, "", url.href);
    } catch (error) { /* El enlace compartible sigue disponible. */ }
  }
  function clear() {
    shown = [];
    output.replaceChildren();
    output.hidden = true;
    if (hint) hint.hidden = true;
    status.textContent = "";
    share.hidden = true;
  }
  function render(slugs) {
    shown = slugs.filter(Boolean);
    const table = node("table");
    if (shown.length === 3) table.className = "razas-comparador-tres";
    table.append(node("caption", "Características de las razas elegidas"));
    const head = node("thead");
    const names = node("tr");
    const first = node("th", "Característica");
    first.scope = "col";
    names.append(first);
    shown.forEach(slug => {
      const field = node("th");
      field.scope = "col";
      const link = node("a", data[slug][0]);
      link.href = "razas/" + slug + ".html";
      field.append(link);
      names.append(field);
    });
    head.append(names);
    table.append(head);
    const body = node("tbody");
    labels.forEach((label, index) => {
      const row = node("tr");
      const heading = node("th", label);
      heading.scope = "row";
      row.append(heading);
      shown.forEach(slug => row.append(node("td", data[slug][index + 1] === "—" ? "Sin dato en la ficha" : data[slug][index + 1] || "Sin dato en la ficha")));
      body.append(row);
    });
    table.append(body);
    output.replaceChildren(table);
    output.hidden = false;
    if (hint) hint.hidden = false;
    status.textContent = "Comparando: " + shown.map(slug => data[slug][0]).join(", ") + ".";
    share.hidden = false;
  }
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    clear();
    const picked = fields.map(field => field.value);
    if (!valid(picked)) {
      status.textContent = "Selecciona razas distintas. La tercera es opcional.";
      fields[picked[0] === picked[1] ? 1 : 2].focus();
      return;
    }
    render(picked);
    save(picked);
  });
  share.addEventListener("click", async function () {
    if (!shown.length) return;
    const url = urlFor(shown);
    url.hash = panel.id;
    try {
      await navigator.clipboard.writeText(url.href);
      status.textContent = "Enlace de la comparación copiado.";
    } catch (error) {
      window.prompt("Copia el enlace de la comparación:", url.href);
    }
  });
  fields.forEach(field => field.addEventListener("change", function () {
    clear();
    save([]);
  }));
  function openFromLink() {
    if (window.location.hash !== "#" + panel.id) return;
    panel.open = true;
    window.requestAnimationFrame(function () {
      if (window.location.hash === "#" + panel.id) panel.scrollIntoView({ block: "start" });
    });
  }
  function restore() {
    const query = new URL(window.location.href).searchParams;
    const selected = params.map(key => query.get(key) || "");
    fields.forEach((field, index) => { field.value = known(selected[index]) ? selected[index] : ""; });
    clear();
    if (valid(selected)) {
      panel.open = true;
      render(selected);
    }
  }
  form.hidden = false;
  window.addEventListener("hashchange", openFromLink);
  window.addEventListener("popstate", restore);
  restore();
  openFromLink();
})();
