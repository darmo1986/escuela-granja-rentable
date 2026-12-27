'use strict';
(() => {
  const {numero, fmt, conectar} = typeof module === 'undefined' ? Mediciones : require('./comun.js');
  function medir(d) {
    if (!['Gallinas','Codornices'].includes(d.especie)) throw new Error('especie');
    const aves = numero(d.aves, 'aves', true);
    const dias = numero(d.dias, 'dias', true);
    const avesDia = String(d.avesDia == null ? '' : d.avesDia).trim() ? numero(d.avesDia, 'avesDia', true) : aves * dias;
    if (!Number.isSafeInteger(avesDia) || avesDia < aves + dias - 1 || (dias === 1 && avesDia !== aves))
      throw new Error('avesDia');
    const inicio = numero(d.inicio, 'inicio', false, true);
    const cargas = numero(d.cargas, 'cargas', false, true);
    const disponible = inicio + cargas;
    if (disponible <= 0) throw new Error('cargas');
    const resto = numero(d.resto, 'resto', false, true);
    const descarte = numero(d.descarte, 'descarte', false, true);
    const margen = 4 * Number.EPSILON * disponible;
    if (resto > disponible + margen) throw new Error('resto');
    const saldo = disponible - resto - descarte;
    if (saldo < -margen) throw new Error('descarte');
    const consumo = Math.abs(saldo) <= margen ? 0 : saldo;
    const precio = numero(d.precio, 'precio', false, true);
    const coste = descarte * precio;
    return {especie:d.especie, moneda:d.moneda, aves, inicio, cargas, precio, dias, disponible, resto, descarte, avesDia,
      consumo, gramos: consumo * 1000 / avesDia, porcentaje: 100 * (descarte / disponible),
      coste, mes: coste / dias * 30, anual: coste / dias * 365};
  }
  if (typeof module !== 'undefined') {module.exports = medir;return;}
  conectar(medir, (r, texto, lista) => {
    const costo = n => fmt(n, 4, 2) + ' ' + r.moneda;
    texto('p', r.especie + ' · ' + fmt(r.dias) + (r.dias === 1 ? ' día' : ' días'));
    texto('p', fmt(r.aves)+' aves al inicio · Saldo inicial de '+fmt(r.inicio)+' kg · Recargas de '+
      fmt(r.cargas)+' kg · Precio de '+costo(r.precio)+' por kg', 'solo-papel');
    texto('p', fmt(r.descarte) + ' kg de desperdicio', 'big');
    texto('p', fmt(r.porcentaje, 2) + ' % del alimento disponible');
    lista([['Costo perdido en el periodo', costo(r.coste)],
      ['En 30 días', costo(r.mes)], ['En 365 días', costo(r.anual)]]);
    texto('p', 'Las proyecciones suponen el mismo desperdicio diario y el mismo precio por kilo.', 'notice');
    texto('h3', 'Balance del lote');
    lista([['Disponible', fmt(r.disponible) + ' kg'], ['Sobrante útil', fmt(r.resto) + ' kg'],
      ['Consumo estimado', fmt(r.consumo) + ' kg'], ['Aves-día', fmt(r.avesDia)],
      ['Por ave y día', fmt(r.gramos) + ' g']]);
    texto('p', 'Si quedó alimento perdido sin pesar, el desperdicio registrado es un mínimo y el consumo puede estar sobreestimado.');
  }, {
    especie:'Elige gallinas o codornices.', aves:'Indica cuántas aves había al comenzar. Usa un entero mayor que cero.',
    dias:'Indica cuántos días completos mediste. Usa un entero mayor que cero.',
    avesDia:'En Aves-día, suma los recuentos diarios sin decimales. Si mediste un solo día, anota el recuento inicial. Incluye al menos un ave por cada día adicional.',
    inicio:'Anota el peso inicial en kg. Escribe 0 si empezaste con el comedero vacío.',
    cargas:'En Pienso servido nuevo, anota los kg de las recargas o escribe 0 si no hubo. La suma del pienso inicial y las recargas debe ser mayor que cero.',
    resto:'El sobrante debe estar entre cero y el total disponible.',
    descarte:'Revisa el descarte. Debe ser cero o más y, sumado al sobrante, no puede superar lo disponible.',
    precio:'Escribe el precio por kilo en tu moneda, sin símbolos. Puede ser cero.'
  });
})();
