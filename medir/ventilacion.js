'use strict';
(() => {
  const {numero, fmt, conectar} = typeof module === 'undefined' ? Mediciones : require('./comun.js');
  // Hy-Line, figura 6 (HLB, 19+ semanas) en m³/h por 1000 aves.
  const tasas = {hl10:[3060,4250], hl21:[5100,6800], hl32:[9340,12000]};
  function abertura(d, lado, objetivo) {
    const n = numero(d[lado], lado, true, true);
    if (!n) return {area:0, flujo:0};
    const ancho = numero(d[lado+'Ancho'], lado+'Ancho');
    const alto = numero(d[lado+'Alto'], lado+'Alto');
    const area = n * ancho * alto / 10000;
    if (!area) throw new Error(lado+'Ancho');
    const dato = d[lado+'V'];
    const v = dato == null || String(dato).trim() === '' ? null : numero(dato, lado+'V', false, true);
    return {area, v, flujo: v === null ? null : 3600 * area * v,
      necesaria: v > 0 ? objetivo.map(q => q / (3600 * v)) : null,
      velocidad: objetivo.map(q => q / (3600 * area))};
  }
  function medir(d) {
    const aves = numero(d.aves, 'aves', true);
    const escenario = d.escenario;
    if (!['Gallinas','Codornices'].includes(d.especie)) throw new Error('especie');
    const propios = escenario === 'propio';
    const gallinas = d.especie === 'Gallinas';
    if (!propios && !(gallinas ? ['hl10','hl21','hl32'] : ['porPeso']).includes(escenario))
      throw new Error('escenario');
    const kg = !propios && !gallinas ? aves * numero(d.peso, 'peso') / 1000 : null;
    let objetivo;
    if (propios) objetivo = [numero(d.objetivo,'objetivo')];
    else if (gallinas) objetivo = tasas[escenario].map(t => t * aves / 1000);
    else objetivo = [kg * numero(d.tasa, 'tasa')];
    const volumen = numero(d.largo, 'largo') * numero(d.ancho, 'ancho') * numero(d.alto, 'alto');
    const entrada = abertura(d, 'entrada', objetivo);
    const salida = abertura(d, 'salida', objetivo);
    if (d.altas !== true) throw new Error('altas');
    return {objetivo, volumen, renovaciones:objetivo.map(q => q/volumen), entrada, salida, kg,
      porAve:objetivo.map(q => q/aves), aves, especie:d.especie};
  }
  if (typeof module !== 'undefined') {module.exports = medir;return;}
  const form = document.querySelector('form');
  const referencias = Array.from(form.elements.escenario.options);
  const mensajes = {aves:'Ingresa el número entero de aves presentes, mayor que cero.',
    especie:'Elige la especie.', escenario:'Elige una referencia compatible o un objetivo técnico propio.',
    peso:'Se necesita el peso promedio medido por codorniz en gramos.',
    tasa:'Ingresa la tasa positiva de tu técnico en m³/h por kg de peso vivo.',
    objetivo:'Indica el caudal total de aire exterior que especifica tu técnico en m³/h.',
    largo:'Indica el largo interior en metros. Debe ser mayor que cero.', ancho:'Indica el ancho interior en metros. Debe ser mayor que cero.',
    alto:'Indica la altura media interior en metros. Debe ser mayor que cero.',
    altas:'Revisa que solo hayas contado aberturas por encima de las aves y las perchas. Marca la casilla para confirmarlo, incluso si anotaste cero.'};
  for (const lado of ['entrada','salida']) {
    mensajes[lado] = 'Indica cuántas aberturas altas de ' + lado + ' tienes. Usa un número entero y escribe 0 si no hay ninguna.';
    mensajes[lado+'Ancho'] = 'Escribe el ancho libre de cada ' + lado + ' en centímetros. Debe ser mayor que cero.';
    mensajes[lado+'Alto'] = 'Escribe el alto libre de cada ' + lado + ' en centímetros. Debe ser mayor que cero.';
    mensajes[lado+'V'] = 'Anota una velocidad media de ' + lado + ' en m/s igual o mayor que cero o deja el campo vacío.';
  }
  function ajustar(f) {
    const cod = f.especie.value === 'Codornices';
    if (f.escenario.dataset.grupo !== f.especie.value) {
      f.escenario.dataset.grupo = f.especie.value;
      f.escenario.textContent = '';
      for (const op of referencias) if (!op.dataset.grupo || op.dataset.grupo === f.especie.value)
        f.escenario.appendChild(op);
      f.escenario.value = '';
    }
    const modo = f.escenario.value;
    const porPeso = cod && modo === 'porPeso';
    for (const [k,mostrar] of [['peso',porPeso],['tasa',porPeso],['objetivo',modo === 'propio']]) {
      f[k].disabled = !mostrar;
      f[k].parentElement.hidden = !mostrar;
    }
    document.getElementById('alcance').textContent = modo === 'propio' ?
      'Usa el caudal de aire exterior para toda la nave que indique tu técnico. No se aplica otro coeficiente.' :
      cod ? 'Usa la tasa de tu técnico para la etapa y el clima del lote o elige el caudal total. No hay una tasa precargada para codornices.' :
      'Solo para Hy-Line Brown de 19 semanas o más. Elige un punto de la tabla para comparar. Para otro lote o temperatura usa un objetivo técnico propio.';
    for (const lado of ['entrada','salida']) {
      const cero = /^0+([.,]0+)?$/.test(f[lado].value.trim());
      for (const k of ['Ancho','Alto','V']) f[lado+k].disabled = cero;
    }
  }
  function dibujar(r, texto, lista) {
    const rango = (valores, unidad, d=3) => valores.map(n => fmt(n,d)).join(' – ') + ' ' + unidad;
    const f = form.elements;
    texto('p',fmt(r.aves)+' '+r.especie.toLowerCase()+' · '+ f.escenario.options[f.escenario.selectedIndex].text);
    texto('p','Nave de '+[f.largo,f.ancho,f.alto].map(el => el.value.trim()).join(' × ')+
      ' m · Solo aberturas por encima de las aves y las perchas.', 'solo-papel');
    texto('p',rango(r.objetivo, 'm³/h'), 'big');
    texto('p','Caudal de aire exterior de referencia para todo el lote.');
    const filas = [['Volumen interior', fmt(r.volumen) + ' m³'],
      ['Renovaciones equivalentes',rango(r.renovaciones,'por hora')],
      ['Por ave',rango(r.porAve,'m³/h')]];
    if (r.kg !== null) filas.unshift(['Peso vivo del lote',fmt(r.kg)+' kg'],
      ['Tasa técnica ingresada', f.tasa.value.trim()+' m³/h por kg']);
    lista(filas);
    for (const lado of ['entrada','salida']) {
      const a = r[lado];
      texto('h3',lado === 'entrada' ? 'Entradas altas' : 'Salidas altas');
      if (a.area === 0) {
        texto('p','0 m². No se registraron pasos altos de este lado. Revisa la ruta del aire antes de dimensionar.', 'notice');
        continue;
      }
      texto('p', f[lado].value+' × ('+f[lado+'Ancho'].value+' × '+f[lado+'Alto'].value+' cm)'+
        (a.flujo === null ? '' : ' · Velocidad media de '+fmt(a.v)+' m/s'), 'solo-papel');
      const m = [['Área libre registrada',fmt(a.area,5)+' m²']];
      if (a.flujo !== null) m.push(['Caudal estimado por este lado',fmt(a.flujo)+' m³/h']);
      if (a.necesaria) {
        m.push(['Área a la velocidad indicada',rango(a.necesaria,'m²',5)]);
        lista(m);
        const extremo = a.necesaria[a.necesaria.length-1];
        const delta = extremo-a.area;
        const punto = a.necesaria.length === 2 ? 'el extremo superior' : 'el objetivo';
        let comparacion = 'El área coincide con ' + punto + '.';
        if (Math.abs(delta)>1e-12*Math.max(a.area,extremo)) {
          comparacion = delta > 0 ?
            'Faltarían ' + fmt(delta,5) + ' m² para ' + punto + ' si la velocidad se mantuviera.' :
            'El área supera en ' + fmt(-delta,5) + ' m² la calculada para ' + punto + '.';
        }
        texto('p',comparacion,'notice');
      } else {
        m.push(['Velocidad que exigiría el área actual',rango(a.velocidad,'m/s')]);
        lista(m);
        texto('p',a.v === 0 ? 'Con velocidad cero no hay paso medido. No se puede dimensionar dividiendo entre cero.' :
          'Falta medir la velocidad. La superficie por sí sola no indica el caudal real.', 'notice');
      }
    }
    texto('p','No sumes ambos lados. Si difieren, revisa las mediciones, las fugas y el viento. La mezcla de aire y el amoniaco se comprueban en la nave.');
  }
  conectar(medir,dibujar,mensajes,ajustar);
})();
