'use strict';
// Interfaz compartida. Los datos se leen únicamente al calcular y nunca se envían.
const Mediciones = (() => {
  function numero(valor, campo, entero = false, permiteCero = false) {
    const s = String(valor == null ? '' : valor).trim();
    if (!/^(?:\d+(?:[.,]\d+)?|[.,]\d+)$/.test(s)) throw new Error(campo);
    const n = Number(s.replace(',', '.'));
    if (!Number.isFinite(n) || n > Number.MAX_SAFE_INTEGER || (entero && !Number.isSafeInteger(n)) ||
        (permiteCero ? n < 0 : n <= 0)) throw new Error(campo);
    return n;
  }
  function fmt(n, digits = 3, min = 0) {
    const v = Math.abs(n);
    if (v !== 0 && (v < 10 ** -digits || v >= 1e12)) return n.toExponential(3).replace('.', ',');
    return n.toLocaleString('es-ES', { maximumFractionDigits: digits, minimumFractionDigits: min });
  }
  function lista(filas) {
    const dl = document.createElement('dl');
    for (const [k,v] of filas) {
      const row = document.createElement('div');
      for (const [tag, t] of [['dt',k],['dd',v]]) {
        const el = document.createElement(tag);
        el.textContent = t;
        row.appendChild(el);
      }
      dl.appendChild(row);
    }
    return dl;
  }
  function conectar(calcular, dibujar, mensajes, ajustar = () => {}) {
    const form = document.querySelector('form');
    const aviso = document.getElementById('error');
    const panel = document.getElementById('resultado');
    const espera = document.getElementById('espera');
    const salida = document.getElementById('datos');
    const ocultar = () => {
      panel.hidden = true;
      document.body.classList.remove('con-resultado');
      espera.hidden = false;
      aviso.hidden = true;
      aviso.textContent = '';
      form.querySelectorAll('[aria-invalid]').forEach(n => {
        n.removeAttribute('aria-invalid');
        n.removeAttribute('aria-errormessage');
      });
      ajustar(form.elements);
    };
    ocultar();
    form.addEventListener('input', ocultar);
    form.addEventListener('change', ocultar);
    form.addEventListener('reset', () => setTimeout(ocultar, 0));
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      ocultar();
      const datos = {};
      for (const input of form.elements) {
        if (input.name && !input.disabled) datos[input.name] = input.type === 'checkbox' ? input.checked : input.value;
      }
      let resultado;
      try {
        resultado = calcular(datos);
      } catch (e) {
        const campo = form.elements.namedItem(e.message);
        aviso.textContent = mensajes[e.message] || 'Revisa los números y las unidades del periodo.';
        aviso.hidden = false;
        if (campo) {
          campo.setAttribute('aria-invalid', 'true');
          campo.setAttribute('aria-errormessage', 'error');
          campo.focus();
        }
        return;
      }
      salida.textContent = '';
      function agregar(tag, texto, clase = '') {
        const el = document.createElement(tag);
        el.className = clase;
        el.textContent = texto;
        salida.appendChild(el);
      }
      dibujar(resultado, agregar, filas => salida.appendChild(lista(filas)));
      espera.hidden = true;
      panel.hidden = false;
      document.body.classList.add('con-resultado');
      panel.focus();
      panel.scrollIntoView({block: 'start'});
    });
    form.querySelector('[type=submit]').disabled = false;
    document.getElementById('editar').onclick = () => {
      const first = form.querySelector('select, input');
      first.focus();
      form.scrollIntoView({block:'start'});
    };
    document.getElementById('imprimir').onclick = () => window.print();
  }
  return {numero, fmt, conectar};
})();
if (typeof module !== 'undefined') module.exports = Mediciones;
