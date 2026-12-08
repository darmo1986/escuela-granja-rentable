/* Pruebas aisladas: sin red, sin credenciales, sin cobros ni correos reales. */
async function comprobar(gs, html, contacto) {
  const checks=[];
  function assert(name, v) { if (!v) throw Error(name); checks.push(name); }
  const keys=["pienso-hacer","pienso-elegir","guia-empezar","alimenta-ponedoras","gallinaza-compostaje","libro-seguimiento-granja","enfermedades-gallinas"];
  const props=new Map([["GR_PACK_STRIPE_SECRET_KEY","sk_test_simulated"],["GR_PACK_PDF_IDS_JSON",JSON.stringify(Object.fromEntries(keys.map((k,i)=>[k,"id_simulado_"+i])))]]);
  const cache=new Map(), mails=[], calls=[];
  let failMail=false, failReservation=false, failMarkSent=false, bytes=1000, quota=100;
  const reservations=[];
  const session={id:"cs_test_simulated123456",mode:"payment",status:"complete",payment_status:"paid",amount_total:1499,currency:"usd",client_reference_id:"pack-7-ebooks",metadata:{gr_producto:"pack-7-ebooks",gr_consentimiento:"digital-inmediato-v1"},customer_details:{email:"prueba@example.invalid"}};
  const ctx={
    LockService:{getScriptLock:()=>({tryLock:()=>true,releaseLock(){}})},
    CacheService:{getScriptCache:()=>({get:k=>cache.get(k),put:(k,v)=>cache.set(k,v)})},
    Utilities:{computeDigest:(a,b)=>b,DigestAlgorithm:{SHA_256:"sha"},Charset:{UTF_8:"utf8"},base64EncodeWebSafe:x=>x},
    MailApp:{getRemainingDailyQuota:()=>quota,sendEmail:x=>{if(x.attachments)reservations.push(props.get("GR_PACK_ENTREGADO_"+session.id));if(failMail)throw Error("simulated");mails.push(x)}},
    PropertiesService:{getScriptProperties:()=>({getProperty:k=>props.get(k),setProperty:(k,v)=>{if((failReservation&&v.startsWith("enviando:"))||(failMarkSent&&v.startsWith("enviado:")))throw Error("simulated");props.set(k,v)}})},
    DriveApp:{getFileById:id=>({isTrashed:()=>false,getMimeType:()=>"application/pdf",getSize:()=>bytes,getBlob:()=>({setName:name=>({id,name})})})},
    UrlFetchApp:{fetch:(u,o)=>{calls.push({u,o});return {getResponseCode:()=>200,getContentText:()=>JSON.stringify(o.method==="post"?{url:"https://checkout.stripe.com/test/simulado"}:session)}}}
  };
  const dispatch=new Function(...Object.keys(ctx),gs+"\nreturn grVentasMejoras_;")(...Object.values(ctx));
  const create={tipo:"stripe-ebook",producto:"pack-7-ebooks",accion:"crear",consentimiento:"digital-inmediato-v1",consentimiento_en:new Date().toISOString(),precio:1};
  const confirm={tipo:"stripe-ebook",producto:"pack-7-ebooks",accion:"confirmar",sessionId:session.id,email:"intruso@example.invalid"};
  for(const producto of keys)for(const accion of ["crear","confirmar"])
    assert("flujo original no interceptado: "+producto+" "+accion,dispatch({tipo:"stripe-ebook",producto,accion})===null);
  assert("pack desactivado sin permiso",dispatch(create).ok===false&&calls.length===0);
  props.set("GR_PACK_ENABLED","si");
  assert("sin consentimiento no cobra",dispatch({...create,consentimiento:""}).ok===false&&calls.length===0);
  bytes=4000000;
  assert("siete archivos demasiado grandes bloquean el pago",dispatch(create).ok===false&&calls.length===0);
  bytes=1000;
  const created=dispatch(create);
  const payload=Object.fromEntries(calls.at(-1).o.payload.split("&").map(pair=>pair.split("=").map(decodeURIComponent)));
  assert("checkout simulado a 1499 centavos",created.url.includes("checkout.stripe.com")&&payload["line_items[0][price_data][unit_amount]"]==="1499");
  assert("retorno con clave aunque no haya sessionStorage",payload.success_url.includes("stripe_pack=1"));
  for(const [field,value] of [["payment_status","unpaid"],["amount_total",300],["currency","eur"],["client_reference_id","otro"],["status","open"]]){
    const before=session[field];session[field]=value;
    assert("rechaza "+field,dispatch(confirm).ok===false&&mails.length===0);
    session[field]=before;
  }
  assert("pago verificado entrega los siete PDF a correo de Stripe",dispatch(confirm).ok===true&&mails.length===1&&mails[0].to===session.customer_details.email&&mails[0].attachments.map(x=>x.name).join("|")===keys.map(x=>x+".pdf").join("|"));
  assert("confirmación repetida no reenvía",dispatch(confirm).ya_enviado===true&&mails.length===1);
  assert("marca previa al correo",reservations[0].startsWith("enviando:")&&props.get("GR_PACK_ENTREGADO_"+session.id).startsWith("enviado:"));
  session.id="cs_test_legacy12345";
  props.set("GR_PACK_ENTREGADO_"+session.id,new Date().toISOString());
  assert("marca histórica sigue bloqueando reenvío",dispatch({...confirm,sessionId:session.id}).ya_enviado===true&&mails.length===1);
  session.id="cs_test_failbefore12345";
  let testConfirm={...confirm,sessionId:session.id};
  failReservation=true;
  assert("sin poder marcar no se intenta enviar",dispatch(testConfirm).ok===false&&reservations.length===1&&mails.length===1);
  failReservation=false;
  session.id="cs_test_failmail12345";
  testConfirm={...confirm,sessionId:session.id};
  failMail=true;
  assert("fallo ambiguo en el correo conserva reserva",dispatch(testConfirm).error==="entrega_pendiente_revision"&&reservations.length===2&&mails.length===1);
  failMail=false;
  assert("un reintento no reenvía correo con resultado ambiguo",dispatch(testConfirm).error==="entrega_pendiente_revision"&&reservations.length===2&&mails.length===1);
  session.id="cs_test_failafter12345";
  testConfirm={...confirm,sessionId:session.id};
  failMarkSent=true;
  assert("caída tras enviar no se da por confirmada",dispatch(testConfirm).error==="entrega_pendiente_revision"&&reservations.length===3&&mails.length===2);
  failMarkSent=false;
  assert("repetir tras caída no manda un segundo correo",dispatch(testConfirm).error==="entrega_pendiente_revision"&&reservations.length===3&&mails.length===2);
  const mailedBeforeContact=mails.length;
  const msg={tipo:"contacto",nombre:"Prueba",email:"usuario@example.invalid",mensaje:"Consulta simulada para validar el formulario."};
  assert("contacto inválido rechazado",dispatch({...msg,email:"mal\n@example.invalid"}).ok===false&&mails.length===mailedBeforeContact);
  assert("trampa anti bot rechazada",dispatch({...msg,_gotcha:"bot"}).ok===false&&mails.length===mailedBeforeContact);
  failMail=true;
  assert("si MailApp falla no se confirma",dispatch(msg).ok===false&&mails.length===mailedBeforeContact);
  failMail=false;
  assert("contacto confirmado solo después del envío",dispatch(msg).enviado===true&&mails.at(-1).to==="ventas@granjarentable.com"&&mails.at(-1).replyTo===msg.email);
  assert("segundo envío válido",dispatch(msg).ok===true);
  assert("límite básico de frecuencia",dispatch(msg).ok===false);
  const formScript=[...contacto.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(x=>x[1]).find(x=>x.includes("gr-contacto-form"));
  const ids={"gr-contacto-nombre":{value:"Prueba"},"gr-contacto-correo":{value:"usuario@example.invalid"},"gr-contacto-mensaje":{value:"Consulta simulada de un móvil."},"gr-contacto-web":{value:""},"gr-contacto-enviar":{disabled:true},"gr-contacto-estado":{textContent:""}};
  let submit,reset=0,request=0,response={ok:true,tipo:"contacto",enviado:true};
  ids["gr-contacto-form"]={action:"https://example.invalid",reportValidity:()=>true,addEventListener:(ev,fn)=>submit=fn,reset:()=>reset++};
  const doc={getElementById:k=>ids[k]};
  const fetchMock=(u,o)=>{request++;return Promise.resolve({ok:true,json:()=>Promise.resolve(response)})};
  new Function("document","fetch","AbortController","setTimeout","clearTimeout",formScript)(doc,fetchMock,undefined,()=>0,()=>{});
  assert("botón disponible con JS",ids["gr-contacto-enviar"].disabled===false);
  submit({preventDefault(){}});submit({preventDefault(){}});
  for(let i=0;i<20;i++)await Promise.resolve();
  assert("bloquea duplicado y confirma éxito",request===1&&reset===1&&ids["gr-contacto-estado"].textContent.includes("Mensaje enviado"));
  response={ok:true};submit({preventDefault(){}});
  for(let i=0;i<20;i++)await Promise.resolve();
  assert("respuesta antigua genérica no produce falso éxito",reset===1&&ids["gr-contacto-estado"].textContent.includes("No hemos podido confirmar"));
  const visible=html.split("<script>")[0].replace(/<!--[\s\S]*?-->/g,"");
  assert("8 botones, 8 consentimientos, 7 precios individuales",[...visible.matchAll(/data-stripe-ebook="([^"]+)"/g)].length===8&&[...visible.matchAll(/data-ebook-check="([^"]+)"/g)].length===8&&[...visible.matchAll(/<p class="precio">3,00 USD<\/p>/g)].length===7);
  assert("precio pack y portadas siete",visible.includes("14,99 USD")&&visible.match(/<div class="ebook-pack-portadas"[\s\S]*?<\/div>/)[0].match(/<img /g).length===7);
  return checks;
}
if(typeof require==="function"&&require.main===module){
  const fs=require("node:fs"),path=require("node:path"),root=path.resolve(__dirname,"../..");
  comprobar(fs.readFileSync(path.join(root,"apps-script/MejorasVentas.gs"),"utf8"),fs.readFileSync(path.join(root,"ebooks/index.html"),"utf8"),fs.readFileSync(path.join(root,"contacto.html"),"utf8"))
    .then(checks=>console.log(checks.length+" comprobaciones simuladas superadas."))
    .catch(e=>{console.error(e);process.exitCode=1;});
}
