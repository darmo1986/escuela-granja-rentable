/**
 * Ampliación aislada para el proyecto existente «Granja Rentable formularios».
 * NO sustituye el backend v12 de Stripe; solo atiende contacto y pack-7-ebooks.
 * No contiene claves, identificadores privados de Drive ni activa un despliegue.
 * Integración y propiedades: docs/mejoras-ventas-20261206.md.
 */
var GR_PACK_CLAVE = "pack-7-ebooks";
var GR_PACK_PRECIO = 1499; // céntimos de USD; nunca se lee del cliente
var GR_PACK_TITULO = "Pack de las 7 guías de Granja Rentable";
var GR_PACK_GUIAS = ["pienso-hacer", "pienso-elegir", "guia-empezar",
  "alimenta-ponedoras", "gallinaza-compostaje", "libro-seguimiento-granja", "enfermedades-gallinas"];
var GR_PACK_URL = "https://granjarentable.com/ebooks/";
var GR_PACK_MAX_BYTES = 20 * 1024 * 1024;
var GR_CONTACTO_DESTINO = "ventas@granjarentable.com";

function grVentasMejoras_(p) {
  p = p || {};
  var contacto = p.tipo === "contacto";
  var pack = p.tipo === "stripe-ebook" && p.producto === GR_PACK_CLAVE;
  if (!contacto && !pack) return null;
  var lock = LockService.getScriptLock();
  var adquirido = false;
  try {
    adquirido = lock.tryLock(20000);
    if (!adquirido) return {ok:false, error:"ocupado"};
    if (contacto) return grContactoEnviar_(p);
    if (p.accion === "crear") return grPackCrear_(p);
    if (p.accion === "confirmar") return grPackConfirmar_(p);
    return {ok:false,error:"accion_invalida"};
  } catch (e) {
    // No exponer claves, datos personales, respuestas de Stripe o IDs privados.
    return {ok:false,error:"servicio_no_disponible"};
  } finally {
    if (adquirido) lock.releaseLock();
  }
}

function grCorreoValido_(email) {
  return typeof email === "string" && email.length <= 160 &&
    /^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email) &&
    !/[\x00-\x1f\x7f]/.test(email);
}

function grContactoEnviar_(p) {
  if (p._gotcha) return {ok:false,error:"solicitud_invalida"};
  var nombre = typeof p.nombre === "string" ? p.nombre.trim() : "";
  var email = typeof p.email === "string" ? p.email.trim() : "";
  var mensaje = typeof p.mensaje === "string" ? p.mensaje.trim() : "";
  if (!nombre || nombre.length > 80 || /[\x00-\x1f\x7f]/.test(nombre) ||
      !grCorreoValido_(email) || mensaje.length < 10 || mensaje.length > 3000 ||
      /\x00/.test(mensaje)) return {ok:false,error:"datos_invalidos"};
  var cache = CacheService.getScriptCache();
  var digest = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, email.toLowerCase(), Utilities.Charset.UTF_8);
  var key = "gr_contacto_" + Utilities.base64EncodeWebSafe(digest);
  var emailCount = Number(cache.get(key) || "0");
  var totalCount = Number(cache.get("gr_contacto_total") || "0");
  if (emailCount >= 3 || totalCount >= 30 || MailApp.getRemainingDailyQuota() < 1)
    return {ok:false,error:"limite_envio"};
  // Guardar el límite antes del envío para evitar bucles de abuso.
  cache.put(key, String(emailCount+1), 900);
  cache.put("gr_contacto_total", String(totalCount+1), 900);
  MailApp.sendEmail({
    to:GR_CONTACTO_DESTINO,
    replyTo:email,
    subject:"Nueva consulta desde Granja Rentable",
    body:"Nombre: "+nombre+"\nCorreo de respuesta: "+email+"\n\nMensaje:\n"+mensaje
  });
  return {ok:true,tipo:"contacto",enviado:true};
}

function grPackConfig_() {
  var props = PropertiesService.getScriptProperties();
  var secret = props.getProperty("GR_PACK_STRIPE_SECRET_KEY") || "";
  if (!/^(sk|rk)_(test|live)_/.test(secret)) throw Error("config");
  var ids = JSON.parse(props.getProperty("GR_PACK_PDF_IDS_JSON") || "{}");
  var vistos = {};
  GR_PACK_GUIAS.forEach(function (slug) {
    var id = ids[slug];
    if (typeof id !== "string" || !/^[a-zA-Z0-9_-]{10,}$/.test(id) || vistos[id]) throw Error("pdf");
    vistos[id] = true;
  });
  return {props:props,secret:secret,ids:ids};
}

function grPackArchivos_(config, adjuntar) {
  var total = 0, adjuntos = [];
  GR_PACK_GUIAS.forEach(function (slug) {
    var file = DriveApp.getFileById(config.ids[slug]);
    if (file.isTrashed() || file.getMimeType() !== "application/pdf") throw Error("pdf");
    total += file.getSize();
    if (total > GR_PACK_MAX_BYTES) throw Error("tamano");
    if (adjuntar) adjuntos.push(file.getBlob().setName(slug+".pdf"));
  });
  return adjuntos;
}

function grPackStripe_(config, method, route, payload) {
  var opts = {method:method,headers:{Authorization:"Bearer "+config.secret},muteHttpExceptions:true};
  if (payload) {
    opts.contentType = "application/x-www-form-urlencoded";
    opts.payload = Object.keys(payload).map(function (k) {
      return encodeURIComponent(k)+"="+encodeURIComponent(payload[k]);
    }).join("&");
  }
  var res = UrlFetchApp.fetch("https://api.stripe.com/v1/"+route,opts);
  if (res.getResponseCode() < 200 || res.getResponseCode() >= 300) throw Error("stripe");
  return JSON.parse(res.getContentText());
}

function grPackCrear_(p) {
  if (p.consentimiento !== "digital-inmediato-v1" ||
      typeof p.consentimiento_en !== "string" ||
      !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/.test(p.consentimiento_en) ||
      !isFinite(Date.parse(p.consentimiento_en)) ||
      Math.abs(Date.now()-Date.parse(p.consentimiento_en)) > 15*60*1000)
    return {ok:false,error:"sin_consentimiento"};
  var config = grPackConfig_();
  if (config.props.getProperty("GR_PACK_ENABLED") !== "si") return {ok:false,error:"pack_no_activo"};
  // Comprobar los siete PDF antes de admitir un pago.
  grPackArchivos_(config,false);
  if (MailApp.getRemainingDailyQuota() < 1) return {ok:false,error:"entrega_no_disponible"};
  var payload = {
    mode:"payment", locale:"es",
    "payment_method_types[0]":"card",
    "line_items[0][price_data][currency]":"usd",
    "line_items[0][price_data][unit_amount]":String(GR_PACK_PRECIO),
    "line_items[0][price_data][product_data][name]":GR_PACK_TITULO,
    "line_items[0][quantity]":"1",
    client_reference_id:GR_PACK_CLAVE,
    "metadata[gr_producto]":GR_PACK_CLAVE,
    "metadata[gr_consentimiento]":"digital-inmediato-v1",
    "metadata[gr_consentimiento_en]":p.consentimiento_en,
    success_url:GR_PACK_URL+"?stripe_session={CHECKOUT_SESSION_ID}&stripe_pack=1#pack-7-ebooks",
    cancel_url:GR_PACK_URL+"?stripe_cancelado=1&stripe_pack=1#pack-7-ebooks"
  };
  var session = grPackStripe_(config,"post","checkout/sessions",payload);
  if (typeof session.url !== "string" || !/^https:\/\/checkout\.stripe\.com\//.test(session.url))
    throw Error("url");
  return {ok:true,url:session.url};
}

function grPackConfirmar_(p) {
  var id = typeof p.sessionId === "string" ? p.sessionId : "";
  if (!/^cs_(test|live)_[A-Za-z0-9_]{10,200}$/.test(id)) return {ok:false,error:"sesion_invalida"};
  var config = grPackConfig_();
  var s = grPackStripe_(config,"get","checkout/sessions/"+encodeURIComponent(id));
  if (s.id !== id || s.mode !== "payment" || s.status !== "complete" ||
      s.payment_status !== "paid" || s.amount_total !== GR_PACK_PRECIO || s.currency !== "usd" ||
      s.client_reference_id !== GR_PACK_CLAVE || !s.metadata ||
      s.metadata.gr_producto !== GR_PACK_CLAVE ||
      s.metadata.gr_consentimiento !== "digital-inmediato-v1")
    return {ok:false,error:"pago_no_confirmado"};
  // El destinatario sale exclusivamente de la sesión verificada de Stripe.
  var email = s.customer_details && s.customer_details.email;
  if (!grCorreoValido_(email)) return {ok:false,error:"correo_no_confirmado"};
  var key = "GR_PACK_ENTREGADO_"+id;
  var estado = config.props.getProperty(key);
  if (estado && estado.indexOf("enviando:") === 0)
    return {ok:false,error:"entrega_pendiente_revision"};
  // Las marcas de entrega anteriores, que solo contienen una fecha, siguen siendo válidas.
  if (estado) return {ok:true,ya_enviado:true,clave:GR_PACK_CLAVE,producto:GR_PACK_TITULO};
  var adjuntos = grPackArchivos_(config,true);
  if (MailApp.getRemainingDailyQuota() < 1) return {ok:false,error:"entrega_no_disponible"};
  // Reservar ANTES de entregar bajo el lock. MailApp no ofrece idempotencia:
  // ante un error ambiguo no volvemos a enviar ni damos el correo por entregado.
  config.props.setProperty(key,"enviando:"+new Date().toISOString());
  try {
    MailApp.sendEmail({
      to:email,replyTo:GR_CONTACTO_DESTINO,
      subject:"Tus 7 guías de Granja Rentable",
      body:"Gracias por tu compra del Pack de las 7 guías (14,99 USD). Adjuntamos las siete guías completas en PDF.\n\n"+
        "Confirmamos que solicitaste la entrega inmediata y reconociste que perderías el derecho de desistimiento al comenzar la descarga (digital-inmediato-v1). Condiciones de venta: https://granjarentable.com/condiciones-venta.html.\n\n"+
        "Las cinco hojas gratuitas de registro están disponibles en https://granjarentable.com/descargas/.\n\nSi algún archivo no llega, responde a este correo.\n\nGranja Rentable",
      attachments:adjuntos
    });
    config.props.setProperty(key,"enviado:"+new Date().toISOString());
  } catch (e) {
    // Conserva «enviando» para conciliación manual sin duplicar la entrega.
    return {ok:false,error:"entrega_pendiente_revision"};
  }
  return {ok:true,clave:GR_PACK_CLAVE,producto:GR_PACK_TITULO};
}
