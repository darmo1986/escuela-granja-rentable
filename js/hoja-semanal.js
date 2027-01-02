(function () {
  'use strict';
  const get = id => document.getElementById(id);
  const table = document.querySelector('.hoja-semana table');
  const rows = Array.from(table.tBodies[0].rows);
  const columns = Array.from(table.tHead.rows[0].cells, cell => cell.textContent);
  const fields = columns.slice(1).map((label, i) => {
    const wrap = document.createElement('label');
    wrap.textContent = label;
    const field = document.createElement(i === 5 ? 'select' : 'input');
    if (i < 5) {
      field.type = 'number'; field.min = '0'; field.step = i < 3 ? '1' : 'any';
      field.inputMode = i < 3 ? 'numeric' : 'decimal';
    } else if (i === 5) {
      for (const value of ['', 'Sí', 'No']) field.add(new Option(value || 'Sin registrar', value));
    } else field.maxLength = 300;
    wrap.append(field); get('campos-dia').append(wrap);
    return field;
  });
  const weekdays = rows.map(row => row.cells[0].textContent);
  const csvHeader = ['Inicio de semana', 'Lote', ...columns];
  const csvHeaderV2 = ['Inicio de semana (CSV 2)', ...csvHeader.slice(1)];
  const today = new Date();
  const localISO = date => [date.getFullYear(), String(date.getMonth()+1).padStart(2,'0'), String(date.getDate()).padStart(2,'0')].join('-');
  const dateField = get('fecha-semana'), dayField = get('dia-registro'), lot = get('nombre-lote');
  let monday, record, sinGuardar = false;
  function avisarSalida(event){
    event.preventDefault();
    event.returnValue = '';
  }
  function marcarPendiente(value){
    sinGuardar = value;
    if (value) window.addEventListener('beforeunload', avisarSalida);
    else window.removeEventListener('beforeunload', avisarSalida);
  }
  weekdays.forEach((label,i) => dayField.add(new Option(label, i)));
  const empty = () => ({lot:'',days:rows.map(() => fields.map(() => ''))});
  function validarRegistro(saved) {
    return saved && typeof saved.lot === 'string' && Array.isArray(saved.days) && saved.days.length===7 &&
      saved.days.every(row=>Array.isArray(row)&&row.length===7&&row.every(v=>typeof v==='string'));
  }
  function load() {
    const selected = dateField.valueAsDate;
    if (!selected) {dateField.value=monday || localISO(new Date());return;}
    const day = (selected.getUTCDay()+6)%7;
    selected.setUTCDate(selected.getUTCDate()-day);
    const siguiente = selected.toISOString().slice(0,10);
    if (sinGuardar && !confirm('Esta semana no se ha guardado. Si cambias de semana perderás los datos que solo están en pantalla. Descarga el CSV antes de salir si quieres conservarlos. ¿Continuar?')) {
      dateField.value = monday;
      return false;
    }
    marcarPendiente(false);
    monday = siguiente;
    dayField.value = String(day);
    record = empty();
    let status = 'Los datos se guardan en este navegador.';
    try {
      const saved = JSON.parse(localStorage.getItem('gr-puesta-'+monday));
      if (validarRegistro(saved)) record=saved;
    } catch {status='Almacenamiento no disponible. Descarga el CSV para conservar la semana.';}
    lot.value=record.lot;get('estado-registro').textContent=status;showDay();render();return true;
  }
  function showDay(){fields.forEach((field,i)=>{field.value=record.days[Number(dayField.value)][i];});}
  function render(){
    rows.forEach((row,d)=>record.days[d].forEach((v,i)=>{row.cells[i+1].textContent=v;}));
    const fmt = n=>n.toLocaleString('es',{maximumFractionDigits:3});
    const total = i=>record.days.reduce((sum,row)=>sum+Number(row[i]||0),0);
    const sunday=new Date(monday+'T00:00:00Z');sunday.setUTCDate(sunday.getUTCDate()+6);
    get('periodo-semana').textContent=(record.lot?record.lot+' · ':'')+'Semana del '+monday+' al '+sunday.toISOString().slice(0,10);
    get('resumen-semana').textContent='Registrado hasta ahora: '+fmt(total(1))+' huevos aprovechables · '+fmt(total(2))+' rotos o no aptos · '+fmt(total(3))+' kg de pienso añadido · '+fmt(total(1)/12)+' docenas aprovechables. Días con anotaciones: '+record.days.filter(row=>row.some(v=>v!=='')).length+' de 7. Agua revisada: '+record.days.filter(row=>row[5]==='Sí').length+' de 7 días.';
  }
  function persist(){
    const key = 'gr-puesta-'+monday;
    const data = JSON.stringify(record);
    let guardado = false;
    try {
      localStorage.setItem(key, data);
      guardado = localStorage.getItem(key) === data;
    } catch {}
    marcarPendiente(!guardado);
    get('estado-registro').textContent = guardado
      ? 'Semana guardada en este navegador.'
      : 'No se ha podido confirmar el guardado. Descarga el CSV antes de salir.';
    render();
    return guardado;
  }
  function moveWeek(offset){
    const date=dateField.valueAsDate;
    date.setUTCDate(date.getUTCDate()+offset);
    dateField.value=date.toISOString().slice(0,10);load();
  }
  get('semana-anterior').onclick=()=>moveWeek(-7);
  get('semana-siguiente').onclick=()=>moveWeek(7);
  get('semana-hoy').onclick=()=>{dateField.value=localISO(new Date());load();};
  fields.forEach((field,i)=>field.addEventListener('input',()=>{
    if(!field.validity.valid){field.reportValidity();return;}
    record.days[Number(dayField.value)][i]=field.value;persist();
  }));
  lot.addEventListener('input',()=>{record.lot=lot.value;persist();});
  dayField.addEventListener('change',showDay);dateField.addEventListener('change',load);
  get('exportar-semana').onclick=()=>{
    // CSV 2 mantiene la protección para hojas de cálculo y distingue ' literal de la protección añadida.
    const escape=value=>'"'+(/^(?:'|[\s]*[=+@-])/.test(value)?"'":'')+value.replace(/"/g,'""')+'"';
    const data=[csvHeaderV2,...record.days.map((values,i)=>[monday,record.lot,weekdays[i],...values])];
    const csv='\uFEFF'+data.map(row=>row.map(escape).join(',')).join('\r\n');
    const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));
    const a=document.createElement('a');a.href=url;a.download='registro-puesta-'+monday+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),10000);
  };
  function parseCSV(text){
    const rows=[];let row=[],cell='',state='initial';
    const s=text.replace(/^\uFEFF/,'').replace(/\r?\n$/,'');
    const addCell=()=>{row.push(cell);cell='';state='initial';};
    for(let i=0;i<s.length;i++){
      const c=s[i];
      if(state==='quoted'){
        if(c!=='"')cell+=c;
        else if(s[i+1]==='"'){cell+='"';i++;}
        else state='closed';
      } else if(c===',') addCell();
      else if(c==='\n'||c==='\r'&&s[i+1]==='\n'){
        addCell();rows.push(row);row=[];if(c==='\r')i++;
      } else if(state==='initial'&&c==='"') state='quoted';
      else{
        if(state==='closed'||c==='"'||c==='\r')throw new Error('formato CSV o comillas incorrectas');
        state='plain';cell+=c;
      }
    }
    if(state==='quoted')throw new Error('comillas sin cerrar');
    addCell();rows.push(row);
    return rows;
  }
  function leerCopia(text){
    const [header,...datos]=parseCSV(text);
    const matches=expected=>header.length===expected.length&&expected.every((v,i)=>header[i]===v);
    const version2=matches(csvHeaderV2);
    if(!version2&&!matches(csvHeader))throw new Error('cabecera desconocida o columnas en otro orden');
    if(datos.length!==weekdays.length||datos.some(r=>r.length!==header.length))throw new Error('debe haber siete filas completas');
    const [inicio]=datos[0];
    const fecha=new Date(inicio+'T00:00:00Z');
    if(!/^\d{4}-\d{2}-\d{2}$/.test(inicio)||!Number.isFinite(fecha.getTime())||
      fecha.toISOString().slice(0,10)!==inicio||fecha.getUTCDay()!==1)throw new Error('la fecha de inicio debe ser un lunes válido');
    function texto(valor,max){
      if(version2&&/^'(?:'|[\s]*[=+@-])/.test(valor))valor=valor.slice(1);
      else if(!version2&&/^'[\s]*[=+@-]/.test(valor))throw new Error('esta copia antigua tiene un apóstrofo ambiguo en el lote o la nota');
      if(valor.length>max||/[\r\n\0]/.test(valor))throw new Error('lote o nota fuera de formato');
      return valor;
    }
    const lote=texto(datos[0][1],100);
    const dias=new Map();
    for(const [fechaFila, loteFila, dia,...valores] of datos){
      if(fechaFila!==inicio||texto(loteFila,100)!==lote)throw new Error('hay fechas o lotes mezclados');
      if(!weekdays.includes(dia)||dias.has(dia))throw new Error('hay un día desconocido o repetido');
      for(let i=0;i<5;i++){
        const valor=valores[i];
        if(valor!==''&&(!/^(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(valor)||
          !Number.isFinite(Number(valor))||(i<3&&!Number.isSafeInteger(Number(valor)))))
          throw new Error('hay un número no válido; usa punto decimal en el CSV');
      }
      if(!['','Sí','No'].includes(valores[5]))throw new Error('hay una opción de agua desconocida');
      valores[6]=texto(valores[6],300);
      dias.set(dia,valores);
    }
    return {inicio,nuevo:{lot:lote,days:weekdays.map(dia=>dias.get(dia))}};
  }
  get('importar-semana').addEventListener('change',()=>{
    const file=get('importar-semana').files[0];
    get('importar-semana').value='';
    if(!file)return;
    file.text().then(text=>{
      let copia;
      try{copia=leerCopia(text);}
      catch(error){
        get('estado-registro').textContent='El archivo no es una copia CSV válida de esta hoja: '+error.message+'. No se ha cambiado nada.';
        return;
      }
      const {inicio,nuevo}=copia;
      let anterior;
      try{
        anterior=inicio===monday ? record : JSON.parse(localStorage.getItem('gr-puesta-'+inicio));
        if(anterior!==null&&!validarRegistro(anterior))throw new Error('registro previo');
      }catch(_){
        get('estado-registro').textContent='No se pudo comprobar la semana de destino. No se ha cambiado nada.';
        return;
      }
      if(inicio!==monday&&sinGuardar&&!confirm('La semana abierta tiene datos sin guardar. Descarga su CSV si quieres conservarlos. ¿Continuar?'))return;
      const hayDatos=anterior&&(anterior.lot!==''||anterior.days.some(r=>r.some(v=>v!=='')));
      if(hayDatos&&!confirm('La semana del '+inicio+' ya tiene datos y se reemplazarán con los del archivo. Si quieres conservarlos, cancela y descarga primero su copia CSV. ¿Continuar?'))return;
      monday=inicio;dateField.value=inicio;dayField.value='0';
      record=nuevo;lot.value=record.lot;const guardado=persist();showDay();
      get('estado-registro').textContent=guardado
        ? 'Semana recuperada desde la copia CSV y guardada en este navegador.'
        : 'Semana cargada en pantalla, pero el guardado no se ha podido confirmar. Descarga el CSV antes de salir.';
    }).catch(()=>{get('estado-registro').textContent='No se ha podido leer el archivo. No se ha cambiado nada.';});
  });
  dateField.value=localISO(today);load();get('editor-semana').hidden=false;get('lote-blanco').hidden=true;
})();
