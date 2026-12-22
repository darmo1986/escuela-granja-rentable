/* Búsqueda local sobre el índice público generado con el blog. */
(function () {
  'use strict';
  var form = document.querySelector('[data-blog-buscar]');
  var source = document.querySelector('[data-blog-indice]');
  var listing = document.querySelector('[data-blog-listado]');
  var results = document.querySelector('[data-blog-resultados]');
  if (!form || !source || !listing || !results) return;
  var entries;
  try { entries = JSON.parse(source.textContent); } catch (error) { return; }
  if (!Array.isArray(entries) || !entries.length) return;
  var input = form.querySelector('input');
  var clear = form.querySelector('[data-blog-limpiar]');
  var status = form.querySelector('[data-blog-estado]');
  var filters = ['categoria', 'especies', 'temas', 'nivel'].map(function (key) {
    return { key: key, control: document.querySelector('[data-blog-filtro="' + key + '"]') };
  }).filter(function (filter) { return filter.control; });
  var order = document.querySelector('[data-blog-orden]');

  function resetFilters() {
    filters.forEach(function (filter) { filter.control.value = ''; });
    if (order) order.value = '';
  }

  // Los selectores solo operan en memoria. Una URL antigua con ?q= sigue
  // resolviendo la consulta original y conserva el país y el fragmento.
  function matchesFilters(entry) {
    return filters.every(function (filter) {
      var selected = filter.control.value;
      if (!selected) return true;
      var field = entry.data[filter.key];
      return Array.isArray(field) ? field.indexOf(selected) !== -1 : field === selected;
    });
  }
  function normalize(text) {
    return text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }
  entries = entries.map(function (entry, index) {
    var labels = [entry.titulo, entry.descripcion, entry.categoria, entry.nivel]
      .concat(entry.especies || [], entry.temas || []);
    return { data: entry, index: index, title: normalize(entry.titulo), category: normalize(entry.categoria), search: normalize(labels.join(' ')) };
  });
  function saveQuery() {
    try {
      var url = new URL(window.location.href);
      var query = input.value.trim();
      if (query) url.searchParams.set('q', query);
      else url.searchParams.delete('q');
      if (url.href !== window.location.href) window.history.replaceState(window.history.state, '', url.href);
    } catch (error) { /* La búsqueda sigue funcionando si el navegador impide actualizar la URL. */ }
  }
  function restoreQuery() {
    resetFilters();
    try { input.value = (new URL(window.location.href).searchParams.get('q') || '').slice(0, 120); }
    catch (error) { input.value = ''; }
    search();
  }
  function search() {
    var term = normalize(input.value);
    if (results.replaceChildren) results.replaceChildren();
    else results.textContent = '';
    var sort = order && order.value;
    if (!term && !sort && !filters.some(function (filter) { return filter.control.value; })) {
      listing.hidden = false;
      results.hidden = true;
      status.textContent = '';
      return;
    }
    var words = term ? term.split(/\s+/) : [];
    var matches = entries.filter(function (entry) {
      return matchesFilters(entry) && words.every(function (word) { return entry.search.indexOf(word) !== -1; });
    });
    function relevance(entry) {
      var score = entry.title === term ? 1000 : entry.title.indexOf(term) !== -1 ? 200 : 0;
      words.forEach(function (word) {
        if (entry.title.split(' ').indexOf(word) !== -1) score += 30;
        else if (entry.title.indexOf(word) !== -1) score += 15;
        if (entry.category.indexOf(word) !== -1) score += 5;
      });
      return score;
    }
    if (sort === 'titulo') {
      var collator = new Intl.Collator('es', { sensitivity: 'base', ignorePunctuation: true, numeric: true });
      matches.sort(function (a, b) { return collator.compare(a.data.titulo, b.data.titulo); });
    } else if (sort === 'nivel') {
      var levels = document.querySelector('[data-blog-filtro="nivel"]');
      var labels = levels ? Array.from(levels.options, function (o) { return o.value; }).slice(1) : [];
      labels.push('');
      function firstLevel(entry) {
        var label = entry.data.nivel;
        var index = labels.indexOf(Array.isArray(label) ? label[0] : label);
        return index >= 0 ? index : labels.length;
      }
      matches.sort(function (a, b) { return firstLevel(a) - firstLevel(b); });
    } else if (term && !sort) {
      matches.sort(function (a, b) { return relevance(b) - relevance(a) || a.index - b.index; });
    }
    listing.hidden = true;
    results.hidden = false;
    status.textContent = matches.length + (matches.length === 1 ? ' resultado' : ' resultados') + ' en artículos y recursos.';
    if (!matches.length) {
      var empty = document.createElement('p');
      empty.textContent = 'No hay coincidencias. Prueba con menos palabras o pulsa «Limpiar filtros y búsqueda» para volver al listado.';
      results.appendChild(empty);
      return;
    }
    matches.forEach(function (entry) {
      var article = document.createElement('article');
      article.className = 'panel blog-resultado';
      var category = document.createElement('p');
      category.className = 'kicker';
      category.textContent = [entry.data.categoria, [].concat(entry.data.nivel).join(' · ')].filter(Boolean).join(' · ');
      var heading = document.createElement('h2');
      var link = document.createElement('a');
      link.href = entry.data.href;
      link.textContent = entry.data.titulo;
      heading.appendChild(link);
      var description = document.createElement('p');
      description.textContent = entry.data.descripcion;
      article.appendChild(category);
      article.appendChild(heading);
      article.appendChild(description);
      results.appendChild(article);
    });
  }
  form.addEventListener('submit', function (event) { event.preventDefault(); search(); saveQuery(); });
  input.addEventListener('input', function () { search(); saveQuery(); });
  filters.forEach(function (filter) { filter.control.addEventListener('change', search); });
  if (order) order.addEventListener('change', search);
  clear.addEventListener('click', function () { input.value = ''; resetFilters(); search(); saveQuery(); input.focus(); });
  window.addEventListener('popstate', restoreQuery);
  restoreQuery();
  form.hidden = false;
})();

