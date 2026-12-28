(function(){
const root=document.body.dataset.root||'';
const PK='gr_progreso',CK='gr_adsterra_consent_v1';
const prog=()=>{try{const p=JSON.parse(localStorage.getItem(PK));if(!p||typeof p!=='object'||Array.isArray(p))return{};const clean={};Object.keys(p).forEach(id=>{const item=p[id];if(item&&typeof item==='object'&&!Array.isArray(item))clean[id]=item;});return clean;}catch(e){return{}}};
const save=p=>{let local=true;try{localStorage.setItem(PK,JSON.stringify(p));}catch(e){local=false;}try{if(window.GRAuth&&GRAuth.guardarCurso)GRAuth.guardarCurso(p);}catch(e){}return local;};
/* Piloto: un banner 300×250 en el primer tercio, siempre con consentimiento. */
function adsOn(){return !!(window.ads && window.ads.activo === true);}
function retirarPiloto(){
  document.querySelectorAll('[data-adsterra-pilot]').forEach(el=>el.remove());
}
function ocultarHuecos(){
  retirarPiloto();
  document.documentElement.classList.remove('ad-ok');
  document.querySelectorAll('.ad-inline,[data-adsterra-pilot]').forEach(el=>el.remove());
}
if(!adsOn())ocultarHuecos();
function adsConfigured(){return !!(window.ads && window.ads.adsterraPilot === true);}
// Ampliación preparada: solo rutas revisadas y activación explícita.
function ampliacionDiscreta(){
  return !!(window.ads && window.ads.ampliacionDiscreta === true &&
    ['/criaderos.html','/tienda/','/tienda/index.html','/blog/','/blog/index.html'].includes(location.pathname));
}
function cajaAdsterra(){
  const box=document.createElement('aside');
  box.dataset.adsterraPilot='1';
  box.setAttribute('aria-label','Publicidad');
  box.style.cssText='margin:12px auto;width:300px;max-width:100%;text-align:center;min-height:270px;box-sizing:border-box;position:static';
  const label=document.createElement('p');
  label.textContent='Promoción de Granja Rentable';
  label.style.cssText='margin:0 0 4px;font-size:12px';
  box.append(label);
  const link=document.createElement('a'),image=document.createElement('img');
  link.href=root+'ebooks/';
  image.src=root+'img/banners/banner-empezar.webp';
  image.alt='Guías de Granja Rentable para empezar con gallinas';
  image.style.cssText='display:block;width:100%;height:auto';
  link.append(image);
  box.append(link);
  return box;
}
function mountAdsterraPilot(){
  if(!adsOn() || !adsConfigured() || paginaSinAnuncios() || esPremiumLocal() || document.querySelector('[data-adsterra-pilot]'))return;
  let accepted=false;
  try{accepted=localStorage.getItem(CK)==='si';}catch(e){}
  if(!accepted)return;
  const extended=ampliacionDiscreta() && document.querySelector('main [data-publicidad-discreta]');
  const board=!extended && document.querySelector('[data-tablon-publicidad]');
  const tercio=!extended && !board && document.querySelector('[data-anuncio-tercio]');
  const home=document.querySelector('main.home-renovada');
  const article=document.querySelector('main .post-body');
  const tools=home && home.querySelector('.gr-tools');
  const primero=home && home.querySelector('.gr-calculator-intro');
  const target=extended || board || tercio || primero || tools || home || article;
  if(!target)return;
  if(extended && extended.getBoundingClientRect().width < 300)return;
  if(window.__grAdTagStarted)return;
  window.__grAdTagStarted=true;
  const lugar=(target===board||target===primero||target===tools)?'afterend':'beforeend';
  target.insertAdjacentElement(lugar,cajaAdsterra());
  /* El segundo banner se monta cuando el piloto ya cargó, para no pisar su atOptions. */
  const cajaPiloto=document.querySelector('[data-adsterra-pilot] script');
  const lanzarFin=()=>montarFinArticulo(article, target);
  if(cajaPiloto){
    cajaPiloto.addEventListener('load',lanzarFin,{once:true});
    cajaPiloto.addEventListener('error',lanzarFin,{once:true});
    setTimeout(lanzarFin, 8000);
  } else {
    setTimeout(lanzarFin, 3000);
  }
}
function montarFinArticulo(article, target){
  /* Segundo banner (fin de artículo): placement propio 32372311.
     Se monta cuando el piloto ya cargó, para no pisar su atOptions. */
  if(window.__grAdFin)return;
  window.__grAdFin=true;
  const fin=article && article.querySelector('.post-relacionados, .post-cta, footer');
  if(!fin || fin===target || fin.contains(target))return;
  const hueco=document.createElement('aside');
  hueco.dataset.adSlot='fin-articulo';
  hueco.setAttribute('aria-label','Publicidad');
  hueco.style.cssText='margin:12px auto;width:300px;max-width:100%;text-align:center;box-sizing:border-box;position:static';
  fin.insertAdjacentElement('beforebegin',hueco);
  const etiqueta=document.createElement('p');
  etiqueta.textContent='Promoción de Granja Rentable';
  etiqueta.style.cssText='margin:0 0 4px;font-size:12px';
  hueco.append(etiqueta);
  const linkFin=document.createElement('a'),imgFin=document.createElement('img');
  linkFin.href=root+'ebooks/';
  imgFin.src=root+'img/banners/banner-alimenta.webp';
  imgFin.alt='Guías en PDF de Granja Rentable';
  imgFin.style.cssText='display:block;width:100%;height:auto';
  linkFin.append(imgFin);
  hueco.append(linkFin);
}
/* Se comprueba Premium antes de montar y antes de cargar el anuncio. */
function esPremiumLocal(){
  if (typeof window.GR_esPremium === 'function' && window.GR_esPremium()) return true;
  var u = window.GRAuth && window.GRAuth.usuarioActual;
  if (u && u.premium) {
    var fh = u.premiumHasta || u.premium_hasta;
    if (fh && Date.parse(fh) > Date.now()) return true;
  }
  return false;
}
window.esPremiumLocal = esPremiumLocal;
function quitarAnuncios(){
  document.documentElement.classList.add('ad-off');
  document.documentElement.classList.remove('ad-ok');
  var b = document.getElementById('cookie-banner');
  if (b) b.remove();
  var nota = document.getElementById('cookie-note');
  if (nota) nota.remove();
  retirarPiloto();
  if(window.__grAdTagStarted)location.reload();
  window.__adsLoaded = 1;
}
window.GR_quitarAnuncios = quitarAnuncios;
function pedirDeNuevo(){
  try { return sessionStorage.getItem('gr_pedir_cookies')==='1'; } catch(e){ return false; }
}
function cerrarPregunta(){
  try { sessionStorage.removeItem('gr_pedir_cookies'); } catch(e){}
}
/* Páginas sin anuncios: legales, cuenta, formularios, examen, ebooks, 404 y listados escasos. */
var ADS_RUTAS_SIN = {
  '/aviso-legal.html':1,'/privacidad.html':1,'/cookies.html':1,'/condiciones-venta.html':1,
  '/contacto.html':1,'/registro.html':1,'/cuenta.html':1,'/lista.html':1,
  '/examen-final.html':1,'/ebooks/':1,'/ebooks/index.html':1,'/404.html':1,
  '/juegos.html':1,'/calculadora.html':1,'/calculadoras.html':1,'/afiliados.html':1,
  '/blog/alimentacion.html':1,'/enfermedades/categoria/respiratorias.html':1,
  '/enfermedades/categoria/parasitarias.html':1
};
function rutaDeContenido(p){
  if(p==='/'||p==='/index.html')return true;
  if(/\/blog\/[^/]+\.html$/.test(p))return true;
  if(p==='/razas.html'||/\/razas\/[^/]+\.html$/.test(p))return true;
  if(/\/(?:curso|guias|faq|app)\.html$/.test(p))return true;
  if(/\/lecciones\/[^/]+\.html$/.test(p))return true;
  if(/\/guia-[^/]+\.html$/.test(p))return true;
  return false;
}
function paginaSinAnuncios(){
  if(document.documentElement.getAttribute('data-ads-pagina')==='no')return true;
  var robots=document.querySelector('meta[name="robots"]');
  if(robots && /noindex/i.test(robots.getAttribute('content')||''))return true;
  var p=location.pathname||'/';
  if(p.length>1&&p.endsWith('/index.html'))p=p.slice(0,-10);
  if(ADS_RUTAS_SIN[p]||ADS_RUTAS_SIN[p+'/'])return true;
  if(/\/(checkout|descargas)\b/.test(p))return true;
  if(rutaDeContenido(p))return false;
  if(ampliacionDiscreta() && ['/criaderos.html','/tienda/','/tienda/index.html','/blog/','/blog/index.html'].includes(location.pathname))return false;
  return true;
}
function loadAds(){
  if(paginaSinAnuncios()){quitarAnuncios();return;}
  if(!adsOn() || !adsConfigured()){ocultarHuecos();return;}
  if(esPremiumLocal()){ quitarAnuncios(); return; }
  if(window.__adsLoaded)return;
  window.__adsLoaded=1;
  mountAdsterraPilot();
}
function consentimientoEstricto(){return true;}
function banner(){
  if(!adsOn() || esPremiumLocal())return;
  if(!adsConfigured())return;
  if(document.getElementById('cookie-banner'))return;
  const b=document.createElement('div');b.id='cookie-banner';b.setAttribute('role','dialog');b.setAttribute('aria-labelledby','cookie-title');
  b.innerHTML='<p id="cookie-title">Si aceptas, cargamos un anuncio de Adsterra. <a href="'+root+'cookies.html">Política de cookies</a>.</p><div class="row"><button type="button" class="btn" data-c="si">Aceptar</button><button type="button" class="btn" data-c="no">Rechazar</button></div>';
  b.addEventListener('click',e=>{const c=e.target.dataset.c;if(!c)return;localStorage.setItem(CK,c);cerrarPregunta();b.remove();if(!adsOn()){ocultarHuecos();return;}if(c==='si'){document.documentElement.classList.add('ad-ok');loadAds();}else{document.documentElement.classList.remove('ad-ok');if(window.__adsLoaded)location.reload();}});
  document.body.appendChild(b);
}
/* Fuera de la UE el aviso va en el flujo de la página: no tapa el contenido. */
function notaLibre(){
  if(!adsOn() || esPremiumLocal() || !adsConfigured() || document.getElementById('cookie-note'))return;
  const n=document.createElement('aside');
  n.id='cookie-note';
  n.setAttribute('role','note');
  n.innerHTML='<span>Este sitio no carga redes de anuncios de terceros.</span> <a href="'+root+'cookies.html">Política de cookies</a> <button type="button" class="btn sec" data-c="no">Cerrar</button>';
  n.addEventListener('click',e=>{
    if(e.target.dataset.c!=='no')return;
    localStorage.setItem(CK,'no');
    cerrarPregunta();
    n.remove();
    document.documentElement.classList.remove('ad-ok');
    if(window.__adsLoaded)location.reload();
  });
  const main=document.querySelector('main');
  if(main)main.prepend(n); else document.body.prepend(n);
}
function abrirAviso(){
  if(!adsOn() || esPremiumLocal()){ quitarAnuncios(); return; }
  if(consentimientoEstricto())banner();
  else {document.documentElement.classList.add('ad-ok');loadAds();notaLibre();}
}
function decidirAnuncios(){
  if(paginaSinAnuncios()){ quitarAnuncios(); return; }
  if(!adsOn() || esPremiumLocal()){ quitarAnuncios(); return; }
  window.__adsLoaded = 0;
  document.documentElement.classList.remove('ad-off');
  var c = null;
  try { c = localStorage.getItem(CK); } catch (e) {}
  if(pedirDeNuevo()){ banner(); }
  else if(consentimientoEstricto()){
    if(c==='si'){ document.documentElement.classList.add('ad-ok'); loadAds(); }
    else if(!c) banner();
  } else if(c==='si'){
    document.documentElement.classList.add('ad-ok');
    loadAds();
  } else if(c!=='no') abrirAviso();
}
function sesionAbierta(){
  try { return !!localStorage.getItem('gr-auth'); } catch (e) { return false; }
}
function premiumConocido(){
  try { return localStorage.getItem('gr_premium_listo') === '1'; } catch (e) { return false; }
}
function esperaPago(){
  try {
    if (/[?&]premium=ok(?:&|$)/.test(location.search)) sessionStorage.setItem('gr_premium_espera', String(Date.now()));
    var t = Number(sessionStorage.getItem('gr_premium_espera') || 0);
    return t > 0 && Date.now() - t < 120000;
  } catch (e) { return false; }
}
function arrancarAnuncios(){
  if(!adsOn() || esPremiumLocal() || esperaPago()){ quitarAnuncios(); return; }
  var sesion = sesionAbierta();
  if (sesion && !premiumConocido()) quitarAnuncios();
  if (!sesion) { decidirAnuncios(); return; }
  if (premiumConocido()) { decidirAnuncios(); return; }
  var listo = false;
  function seguir(){
    if (!adsOn() || esPremiumLocal() || esperaPago()) { quitarAnuncios(); listo = true; return; }
    if (!premiumConocido() || listo) return;
    listo = true;
    decidirAnuncios();
  }
  window.addEventListener('gr-premium', seguir);
  setTimeout(function () {
    if (listo || esPremiumLocal() || esperaPago() || !adsOn()) return;
    listo = true;
    decidirAnuncios();
  }, 1500);
  setTimeout(function () {
    if (listo) return;
    listo = true;
    window.removeEventListener('gr-premium', seguir);
    if (!adsOn() || esPremiumLocal()) quitarAnuncios();
    else decidirAnuncios();
  }, 12000);
}
/* Una retirada en otra pestaña elimina también el anuncio de esta página. */
window.addEventListener('storage',e=>{
  if(e.key!==CK && e.key!==null)return;
  let accepted=false;
  try{accepted=localStorage.getItem(CK)==='si';}catch(err){}
  if(!accepted){retirarPiloto();window.__adsLoaded=0;document.documentElement.classList.remove('ad-ok');if(window.__grAdTagStarted)location.reload();}
});
arrancarAnuncios();

/* El buscador de cabecera usa el índice público del blog, que resuelve ?q=. */
const buscadorCabecera=document.getElementById('buscador-cabecera');
if(buscadorCabecera){
  buscadorCabecera.action=new URL(root+'blog/',location.href).toString();
  buscadorCabecera.method='get';
}

/* Preferencias accesibles y persistentes; conserva CK y los valores si/no del banner. */
let dialogoPreferenciasCookies=null;
let enlacePreferenciasCookies=null;
function crearDialogoPreferenciasCookies(){
  const d=document.createElement('dialog');
  d.id='cookie-preferences';
  d.setAttribute('aria-labelledby','cookie-preferences-title');
  d.setAttribute('aria-describedby','cookie-preferences-description');
  d.style.cssText='box-sizing:border-box;width:38rem;max-width:calc(100% - 2rem);padding:1.25rem;border:1px solid #777;border-radius:1rem;background:#fff;color:#20251f;box-shadow:0 1rem 3rem rgba(0,0,0,.28);line-height:1.5';
  d.innerHTML='<h2 id="cookie-preferences-title">Preferencias de cookies</h2>'+
    '<p id="cookie-preferences-description">Elige si aceptas o rechazas la carga de anuncios descrita en el aviso del sitio. La elección se guarda en este navegador y puedes cambiarla desde este enlace.</p>'+
    '<fieldset style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #888;border-radius:.5rem">'+
      '<legend>Tu elección</legend>'+
      '<label style="display:block;margin:.4rem 0"><input type="radio" name="gr-cookie-preference" value="si"> Aceptar</label>'+
      '<label style="display:block;margin:.4rem 0"><input type="radio" name="gr-cookie-preference" value="no"> Rechazar</label>'+
    '</fieldset>'+
    '<p data-cookie-status role="status" aria-live="polite"></p>'+
    '<div style="display:flex;flex-wrap:wrap;gap:.5rem;align-items:center">'+
      '<button type="button" class="btn gold" data-cookie-action="accept">Aceptar</button>'+
      '<button type="button" class="btn sec" data-cookie-action="reject">Rechazar</button>'+
      '<button type="button" class="btn" data-cookie-action="save">Guardar preferencias</button>'+
      '<button type="button" class="btn sec" data-cookie-action="close">Cerrar</button>'+
    '</div>';
  d.addEventListener('click',e=>{
    const button=e.target&&e.target.closest?e.target.closest('[data-cookie-action]'):null;
    if(!button){if(e.target===d&&d.open)d.close();return;}
    const action=button.dataset.cookieAction;
    if(action==='close'){if(d.open)d.close();return;}
    let choice=action==='accept'?'si':action==='reject'?'no':'';
    if(action==='save'){
      const selected=d.querySelector('input[name="gr-cookie-preference"]:checked');
      if(!selected){d.querySelector('[data-cookie-status]').textContent='Selecciona Aceptar o Rechazar antes de guardar.';return;}
      choice=selected.value;
    }
    if(choice!=='si'&&choice!=='no')return;
    try{localStorage.setItem(CK,choice);}catch(err){d.querySelector('[data-cookie-status]').textContent='No se pudo guardar la elección en este navegador.';return;}
    cerrarPregunta();
    location.reload();
  });
  d.addEventListener('close',()=>{if(enlacePreferenciasCookies&&enlacePreferenciasCookies.isConnected)enlacePreferenciasCookies.focus();});
  document.body.appendChild(d);
  return d;
}
function abrirPreferenciasCookies(link){
  enlacePreferenciasCookies=link;
  if(!dialogoPreferenciasCookies)dialogoPreferenciasCookies=crearDialogoPreferenciasCookies();
  let choice='';
  try{choice=localStorage.getItem(CK)||'';}catch(err){}
  dialogoPreferenciasCookies.querySelectorAll('input[name="gr-cookie-preference"]').forEach(input=>{input.checked=input.value===choice;});
  const status=dialogoPreferenciasCookies.querySelector('[data-cookie-status]');
  status.textContent=choice==='si'?'Elección guardada: Aceptar.':choice==='no'?'Elección guardada: Rechazar.':'Aún no hay una elección guardada.';
  if(typeof dialogoPreferenciasCookies.showModal==='function')dialogoPreferenciasCookies.showModal();
  else{dialogoPreferenciasCookies.setAttribute('open','');dialogoPreferenciasCookies.setAttribute('role','dialog');dialogoPreferenciasCookies.setAttribute('aria-modal','true');}
  const current=dialogoPreferenciasCookies.querySelector('input[name="gr-cookie-preference"]:checked');
  (current||dialogoPreferenciasCookies.querySelector('[data-cookie-action="accept"]')).focus();
}
document.querySelectorAll('[data-cookie-config]').forEach(link=>link.addEventListener('click',e=>{
  e.preventDefault();
  abrirPreferenciasCookies(link);
}));
/* ── Progreso, lecciones nuevas (L05A–L06C) y tests ── */
const passed=id=>!!(prog()[id]&&prog()[id].aprobado);
const shuf=a=>{for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const esc=s=>String(s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const VIDEO_RE=/^[a-z0-9_-]+\.mp4$/i;
const EXAM_RE=/^[a-z0-9_-]+\.json$/i;
const ID_RE=/^[a-z0-9]+$/;

function paintProgress(){
  const lis=[...document.querySelectorAll('.lesson.ok')];
  if(!lis.length)return;
  let n=0,next=null;
  lis.forEach((li,i)=>{const id=li.dataset.id,st=li.querySelector('.st'),a=li.querySelector('a');
    li.classList.remove('done','locked');
    if(a){if(a.getAttribute('href'))a.dataset.lessonHref=a.getAttribute('href');if(a.dataset.lessonHref)a.setAttribute('href',a.dataset.lessonHref);a.removeAttribute('aria-disabled');if(a.title==='Aprueba antes la lección anterior')a.removeAttribute('title');}
    if(passed(id)){n++;li.classList.add('done');st.textContent='✔ '+prog()[id].mejor+' pts';}
    else if(lis.slice(0,i).some(prev=>!passed(prev.dataset.id))){li.classList.add('locked');st.textContent='🔒';if(a){a.removeAttribute('href');a.setAttribute('aria-disabled','true');a.title='Aprueba antes la lección anterior';}}
    else {st.textContent='';if(!next)next=li;}
  });
  const tot=lis.length;
  const bar=document.getElementById('pbar'),txt=document.getElementById('ptxt');
  if(bar)bar.style.width=(100*n/tot)+'%';
  if(txt)txt.textContent='Progreso: '+n+' de '+tot+' tests de lección aprobados'+(passed('final')?(n<tot?' · Tu aprobado del examen final sigue guardado. Para volver a abrirlo, aprueba los tests pendientes.':' · Examen final aprobado 🎓'):'');
  const fb=document.getElementById('finalbtn');
  if(fb){if(!fb.dataset.label){fb.dataset.label=fb.textContent;fb.dataset.href=fb.getAttribute('href')||'examen-final.html';}fb.classList.toggle('dis',n<tot);if(n<tot){fb.textContent='🔒 Examen final (aprueba los tests de las lecciones)';fb.removeAttribute('href');fb.setAttribute('aria-disabled','true');}else{fb.textContent=fb.dataset.label;fb.setAttribute('href',fb.dataset.href);fb.removeAttribute('aria-disabled');}}
  const b=document.getElementById('continuar');
  if(!b)return;
  if(!b.dataset.label){b.dataset.label=b.textContent;b.dataset.href=b.getAttribute('href')||'lecciones/l01.html';}
  b.textContent=b.dataset.label;b.href=b.dataset.href;
  if(n&&next){const a=next.querySelector('a');b.textContent='Continuar: '+next.querySelector('.code').textContent;if(a)b.href=a.getAttribute('href');}
  else if(n===tot){b.textContent=passed('final')?'¡Curso completado! 🎓':'Ir al examen final';b.href='examen-final.html';}
}
function paintLocks(){
  const req=document.querySelector('[data-requires]');
  if(!req||!req.dataset.requires)return;
  const need=req.dataset.requires.split(' ').filter(Boolean);
  const locked=need.some(id=>!passed(id));
  const msg=req.querySelector('.lock-msg');if(msg)msg.hidden=!locked;
  const priorFinalNote=req.querySelector('[data-final-aprobado]');
  if(priorFinalNote)priorFinalNote.hidden=!(locked&&passed('final'));
  req.querySelectorAll('.lockable').forEach(e=>{e.hidden=locked;});
  if(locked)req.querySelectorAll('.lockable video, .lockable audio').forEach(e=>e.pause());
  req.querySelectorAll('.lockable iframe').forEach(e=>{if(locked&&e.getAttribute('src')){e.dataset.lockedSrc=e.getAttribute('src');e.removeAttribute('src');}else if(!locked&&e.dataset.lockedSrc){e.setAttribute('src',e.dataset.lockedSrc);delete e.dataset.lockedSrc;}});
}
function bindQuizzes(scope){
  (scope||document).querySelectorAll('.quiz').forEach(q=>{
    if(q.hidden)return;
    if(q.dataset.bound)return;
    q.dataset.bound='1';
    const w=q.querySelector('.qwrap'),pass=+q.dataset.pass,key=q.dataset.key;
    if(!w||!q.dataset.exam)return;
    fetch(q.dataset.exam).then(r=>{if(!r.ok)throw new Error('exam');return r.json();}).then(ex=>{
      function render(){
        const qs=shuf(ex.preguntas.map(x=>({...x,ops:shuf(x.opciones.map((t,i)=>({t,ok:i===x.correcta})))})));
        const prev=prog()[key];
        const versionNote=typeof ex.nota_version==='string'&&ex.nota_version.trim();
        w.innerHTML=(versionNote?'<p class="quiz-version-note">'+esc(versionNote)+'</p>':'')+(prev?'<p>Tu mejor nota: <strong>'+prev.mejor+'/'+qs.length+'</strong>'+(prev.aprobado?' ✔ aprobado':'')+'</p>':'')+
          qs.map((x,n)=>'<div class="q"><p>'+(n+1)+'. '+esc(x.pregunta)+'</p>'+x.ops.map((o,k)=>'<label><input type="radio" name="'+key+n+'" value="'+k+'">'+esc(o.t)+'</label>').join('')+'<div class="exp" hidden>'+esc(x.explicacion||'')+'</div></div>').join('')+
          '<div class="res"></div><button class="btn corr">Corregir</button>';
        w.querySelector('.corr').onclick=()=>{
          const blocks=[...w.querySelectorAll('.q')];const sin=blocks.filter(b=>!b.querySelector('input:checked')).length;
          if(sin&&!confirm('Te faltan '+sin+' preguntas por responder. ¿Corregir igualmente?'))return;
          let ok=0;blocks.forEach((b,n)=>{const ops=qs[n].ops,ch=b.querySelector('input:checked');b.querySelectorAll('input').forEach(i=>{i.disabled=true;if(ops[+i.value].ok)i.parentNode.classList.add('right');});
            if(ch&&ops[+ch.value].ok)ok++;else{if(ch)ch.parentNode.classList.add('wrong');b.querySelector('.exp').hidden=false;}});
          const ap=ok>=pass,pr=prog(),o=pr[key]||{mejor:0,aprobado:false};o.mejor=Math.max(o.mejor,ok);o.aprobado=o.aprobado||ap;o.fecha=new Date().toISOString();pr[key]=o;const guardadoLocal=save(pr);
          const r=w.querySelector('.res');r.className='res result '+(ap?'pass':'fail');
          r.innerHTML=(ap?'🎉 ¡Aprobado! ':'Casi… ')+ok+' de '+blocks.length+' aciertos (necesitas '+pass+'). '+(ap?'':'Repasa las explicaciones de las falladas y vuelve a intentarlo.')+'<br><button class="btn retry" style="margin-top:8px">Repetir test</button>';
          if(!guardadoLocal){const nota=document.createElement('p');nota.textContent='No se ha podido guardar una copia del progreso en este navegador.';r.appendChild(nota);}
          r.querySelector('.retry').onclick=()=>{render();q.scrollIntoView();};
          w.querySelector('.corr').remove();r.scrollIntoView({behavior:'smooth',block:'center'});
        };
      }
      render();
    }).catch(()=>{w.textContent='No se pudo cargar el test. Revisa tu conexión.';});
  });
}
async function cursoWeb(){
  if(window.__cursoWeb)return window.__cursoWeb;
  try{
    const r=await fetch(root+'data/curso-web.json');
    if(!r.ok)throw new Error('curso');
    window.__cursoWeb=await r.json();
  }catch(e){window.__cursoWeb=null;}
  return window.__cursoWeb;
}
function promoteLesson(li,L){
  const withExam=!!(L.examen&&EXAM_RE.test(L.examen));
  li.classList.remove('soon');
  li.classList.add(withExam?'ok':'play');
  const row=li.querySelector('.lrow');
  if(row&&row.tagName!=='A'){
    const a=document.createElement('a');
    a.className='lrow';
    a.href=root+'leccion.html?id='+encodeURIComponent(L.id);
    while(row.firstChild)a.appendChild(row.firstChild);
    row.replaceWith(a);
  }
  const st=li.querySelector('.st');
  if(st&&!withExam)st.textContent='Video';
  const dur=li.querySelector('.dur');
  if(dur)dur.textContent=L.minutos?(L.minutos+' min'):'Video';
  const more=li.querySelector('.card-more p');
  if(more&&L.descripcion)more.textContent=L.descripcion;
}
function lessonMedia(enlace){
  const s=String(enlace||'').trim();
  if(!s||/[\s<>"']/.test(s))return null;
  if(/^videos\/[a-z0-9_-]+\.mp4$/i.test(s))return {kind:'file',src:root+s};
  if(/^[a-z0-9_-]+\.mp4$/i.test(s))return {kind:'file',src:root+'videos/'+s};
  let u;
  try{u=new URL(s);}catch(e){return null;}
  if(u.protocol!=='https:')return null;
  const host=u.hostname.replace(/^www\./,'');
  if(host==='youtu.be'){
    const id=u.pathname.replace(/^\//,'').split('/')[0];
    return /^[a-zA-Z0-9_-]{6,}$/.test(id)?{kind:'youtube',id}:null;
  }
  if(host==='youtube.com'||host==='youtube-nocookie.com'){
    const fromPath=(u.pathname.match(/\/(?:embed|shorts)\/([a-zA-Z0-9_-]{6,})/)||[])[1]||'';
    const id=u.searchParams.get('v')||fromPath;
    return /^[a-zA-Z0-9_-]{6,}$/.test(id)?{kind:'youtube',id}:null;
  }
  if(/\.mp4$/i.test(u.pathname))return {kind:'file',src:s};
  return null;
}
function paintLessonSlot(slot,enlace){
  const media=lessonMedia(enlace);
  if(!media){
    slot.textContent='';
    const p=document.createElement('p');
    p.className='ph video-soon';
    p.textContent='Próximamente';
    slot.appendChild(p);
    return;
  }
  if(media.kind==='youtube'){
    const b=document.createElement('button');
    b.type='button';
    b.className='yt-facade';
    b.textContent='Ver el vídeo';
    b.addEventListener('click',function(){
      const f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(media.id)+'?rel=0';
      f.title='Vídeo de la lección';
      f.allow='accelerometer; encrypted-media; picture-in-picture';
      f.allowFullscreen=true;
      f.loading='lazy';
      slot.replaceChildren(f);
    });
    slot.replaceChildren(b);
    return;
  }
  const v=document.createElement('video');
  v.controls=true;
  v.playsInline=true;
  v.preload='none';
  v.poster=root+'img/logo.jpg';
  v.src=media.src;
  slot.replaceChildren(v);
}
async function promoteFromJson(){
  const list=document.querySelector('ul.lessons');
  if(!list)return;
  const data=await cursoWeb();
  if(!data||!Array.isArray(data.lecciones))return;
  data.lecciones.forEach(L=>{
    if(!lessonMedia(L.enlace)||!ID_RE.test(L.id||''))return;
    const li=list.querySelector('.lesson.soon[data-id="'+L.id+'"]');
    if(li)promoteLesson(li,L);
  });
}
async function mountLessonVideos(){
  const slots=[...document.querySelectorAll('[data-lesson-video]')];
  if(!slots.length)return;
  const data=await cursoWeb();
  const by={};
  ((data&&data.lecciones)||[]).forEach(function(L){if(L&&L.id)by[L.id]=L;});
  slots.forEach(function(slot){
    const L=by[slot.getAttribute('data-lesson-video')]||null;
    paintLessonSlot(slot,L&&L.enlace);
  });
}
async function renderDynamicLesson(){
  const host=document.getElementById('leccion-dyn');
  if(!host)return;
  const id=new URLSearchParams(location.search).get('id')||'';
  const data=await cursoWeb();
  if(!data||!ID_RE.test(id)){host.innerHTML='<p>No encontramos esa lección. <a href="'+root+'curso.html">Volver al curso</a>.</p>';return;}
  const lessons=data.lecciones||[];
  const idx=lessons.findIndex(x=>x.id===id);
  const L=idx>=0?lessons[idx]:null;
  if(!L){host.innerHTML='<p>No encontramos esa lección. <a href="'+root+'curso.html">Volver al curso</a>.</p>';return;}
  const media=lessonMedia(L.enlace);
  const withExam=!!(L.examen&&EXAM_RE.test(L.examen));
  const prev=withExam?lessons.slice(0,idx).filter(x=>x.estado==='disponible'&&x.examen&&EXAM_RE.test(x.examen)).map(x=>x.id):[];
  if(prev.length)host.dataset.requires=prev.join(' ');
  let html='<p class="crumb"><a href="'+root+'curso.html">Curso</a> › '+esc(L.codigo||'')+'</p>';
  html+='<h1><span class="code">'+esc(L.codigo||'')+'</span> '+esc(L.titulo||'')+'</h1>';
  html+='<div class="lock-msg" hidden>Esta lección se abre cuando apruebes las anteriores. <a href="'+root+'curso.html">Ver tu progreso</a>.</div>';
  html+='<div class="video lockable" data-lesson-video="'+esc(L.id)+'"><p class="ph video-soon">Próximamente</p></div>';
  if(!media){
    if(L.descripcion)html+='<section class="texto"><h2>De qué trata</h2><p>'+esc(L.descripcion)+'</p></section>';
    host.innerHTML=html;
    return;
  }
  if(L.descripcion)html+='<section class="texto lockable"><h2>De qué trata</h2><p>'+esc(L.descripcion)+'</p></section>';
  if(withExam){
    html+='<section class="quiz lockable" data-exam="'+esc(root+'data/examenes/'+L.examen)+'" data-pass="10" data-key="'+esc(L.id)+'"><h2>Test de la lección</h2><p>Apruebas con 10 aciertos.</p><div class="qwrap">Cargando test…</div></section>';
  }
  host.innerHTML=html;
  const t=document.querySelector('title');
  if(t)t.textContent=(L.codigo?L.codigo+': ':'')+(L.titulo||'Lección')+' | Curso Granja Rentable';
}
async function mountFinalVideos(){
  const box=document.getElementById('videos-finales');
  if(!box)return;
  const data=await cursoWeb();
  const by={};
  ((data&&data.lecciones)||[]).forEach(function(L){if(L&&L.id)by[L.id]=L;});
  const base=String((data&&data.videoBaseUrl)||'videos/').replace(/^\/+/,'');
  box.querySelectorAll('.final-slot').forEach(function(slot){
    const L=by[slot.getAttribute('data-id')]||{};
    const name=String(L.videoFinal||'').trim();
    if(!VIDEO_RE.test(name)){
      slot.innerHTML='<p>Video final pendiente de aprobación. No hay archivo ni dirección.</p>';
      return;
    }
    slot.innerHTML='<video controls preload="metadata" playsinline poster="'+esc(root+'img/logo.jpg')+'" src="'+esc(root+base+name)+'"></video>';
  });
}
paintProgress();
paintLocks();
bindQuizzes();
function refrescarProgreso(){paintProgress();paintLocks();bindQuizzes();}
window.addEventListener('gr-progreso',refrescarProgreso);
window.addEventListener('storage',function(event){if(event.key===PK||event.key===null)refrescarProgreso();});
(async function(){
  await promoteFromJson();
  paintProgress();
  await renderDynamicLesson();
  await mountLessonVideos();
  await mountFinalVideos();
  paintLocks();
  bindQuizzes();
})();
})();

