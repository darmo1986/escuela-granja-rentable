/* País antes del primer pintado.
   Orden: ?pais= → elección guardada → zona horaria → idioma (solo si el
   código de país está en la lista) → México. Un inglés genérico no
   se convierte en Estados Unidos.
   El aviso de anuncios mira la zona horaria, sin llamar a nadie:
   UE, EEE, Reino Unido, Suiza, Brasil, zona desconocida o GPC piden Aceptar. */
(function () {
  document.documentElement.classList.add("js");
  // La web ya no usa recomendaciones. Algunos enlaces antiguos traían un correo.
  // Quitamos solo «ref» antes del resto de scripts, sin recargar ni recodificar otros parámetros.
  try {
    var parametros = location.search.slice(1).split("&");
    var resto = parametros.filter(function (par) {
      return !new URLSearchParams(par).has("ref");
    });
    if (resto.length !== parametros.length) {
      var consulta = resto.join("&");
      history.replaceState(history.state, "", location.origin + location.pathname +
        (consulta ? "?" + consulta : "") + location.hash);
    }
  } catch (eRef) { /* La página sigue disponible si el navegador bloquea el historial. */ }
  function zonaEstricta(tz) {
    if (!tz || tz === "UTC" || tz.indexOf("Etc/") === 0) return true;
    if (tz.indexOf("Europe/") === 0) return true;
    var extra = {
      "Atlantic/Azores": 1, "Atlantic/Madeira": 1, "Atlantic/Canary": 1,
      "Atlantic/Reykjavik": 1, "Atlantic/Faroe": 1, "Atlantic/Faeroe": 1,
      "Atlantic/Jan_Mayen": 1, "Arctic/Longyearbyen": 1,
      "Africa/Ceuta": 1, "Asia/Nicosia": 1, "Asia/Famagusta": 1,
      "Indian/Reunion": 1, "Indian/Mayotte": 1,
      "America/Cayenne": 1, "America/Guadeloupe": 1, "America/Martinique": 1,
      "America/Marigot": 1, "America/St_Barthelemy": 1,
      "America/Noronha": 1, "America/Belem": 1, "America/Fortaleza": 1,
      "America/Recife": 1, "America/Araguaina": 1, "America/Maceio": 1,
      "America/Bahia": 1, "America/Sao_Paulo": 1, "America/Campo_Grande": 1,
      "America/Cuiaba": 1, "America/Santarem": 1, "America/Porto_Velho": 1,
      "America/Boa_Vista": 1, "America/Manaus": 1,       "America/Eirunepe": 1,
      "America/Rio_Branco": 1, "America/Porto_Acre": 1
    };
    if (extra[tz]) return true;
    if (!/^(Africa|America|Asia|Atlantic|Australia|Indian|Pacific)\//.test(tz)) return true;
    return false;
  }
  /* Premium caduca. Sin fecha futura, gr_premium = "1" no vale. */
  function premiumVigente() {
    try {
      var marca = localStorage.getItem("gr_premium");
      var hasta = localStorage.getItem("gr_premium_hasta");
      var fin = hasta ? Date.parse(hasta) : NaN;
      if (marca === "1" && fin > Date.now()) return true;
      if (marca || hasta) {
        localStorage.removeItem("gr_premium");
        localStorage.removeItem("gr_premium_hasta");
      }
    } catch (eP) {}
    return false;
  }
  window.GR_esPremium = premiumVigente;
  var tz = "";
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (eTz) {}
  var estricto = zonaEstricta(tz);
  try { if (navigator.globalPrivacyControl === true) estricto = true; } catch (eG) {}
  /* «libre» solo fuera de la UE, el EEE, el Reino Unido y Suiza.
     Europa (incluye Reino Unido y Suiza), los territorios de la lista
     y una zona desconocida piden Aceptar antes. */
  document.documentElement.dataset.ads = estricto ? "ue" : "libre";
  try {
    var rutaAds = location.pathname || "/";
    var sinAnuncios = /\/(aviso-legal|privacidad|cookies|condiciones-venta|contacto|registro|cuenta|lista|examen-final|juegos|calculadora|calculadoras|afiliados|404)(\.html)?$/.test(rutaAds) || /\/ebooks\/?$/.test(rutaAds) || /\/blog\/alimentacion\.html$/.test(rutaAds) || /\/enfermedades\/categoria\/(respiratorias|parasitarias)\.html$/.test(rutaAds);
    if (sinAnuncios) document.documentElement.setAttribute("data-ads-pagina", "no");
    if (premiumVigente()) document.documentElement.classList.add("ad-off");
  } catch (e0) {}
  var map = {
    "America/Mexico_City": "MX",
    "America/Monterrey": "MX",
    "America/Merida": "MX",
    "America/Cancun": "MX",
    "America/Chihuahua": "MX",
    "America/Ciudad_Juarez": "MX",
    "America/Ojinaga": "MX",
    "America/Hermosillo": "MX",
    "America/Mazatlan": "MX",
    "America/Tijuana": "MX",
    "America/Matamoros": "MX",
    "America/Bahia_Banderas": "MX",
    "America/New_York": "US",
    "America/Detroit": "US",
    "America/Chicago": "US",
    "America/Indiana/Indianapolis": "US",
    "America/Kentucky/Louisville": "US",
    "America/Denver": "US",
    "America/Boise": "US",
    "America/Phoenix": "US",
    "America/Los_Angeles": "US",
    "America/Anchorage": "US",
    "America/Honolulu": "US",
    "America/Bogota": "CO",
    "America/Lima": "PE",
    "Europe/Madrid": "ES",
    "Atlantic/Canary": "ES",
    "America/Buenos_Aires": "AR",
    "America/Argentina/Buenos_Aires": "AR",
    "America/Argentina/Cordoba": "AR",
    "America/Cordoba": "AR",
    "America/Argentina/Mendoza": "AR",
    "America/Mendoza": "AR",
    "America/Argentina/Salta": "AR",
    "America/Argentina/Tucuman": "AR",
    "America/Caracas": "VE",
    "America/Guayaquil": "EC",
    "Pacific/Galapagos": "EC",
    "America/Santo_Domingo": "DO",
    "America/Santiago": "CL",
    "America/Punta_Arenas": "CL",
    "America/Asuncion": "PY",
    "America/Montevideo": "UY",
    "America/La_Paz": "BO",
    "America/Guatemala": "GT",
    "America/Tegucigalpa": "HN",
    "America/El_Salvador": "SV",
    "America/Managua": "NI",
    "America/Costa_Rica": "CR",
    "America/Panama": "PA"
  };
  var p = "";
  try {
    var q = new URLSearchParams(location.search).get("pais");
    if (q) {
      p = q.toUpperCase();
      localStorage.setItem("gr_pais", p);
    }
    if (!p) p = localStorage.getItem("gr_pais") || "";
    if (!p) p = map[tz] || "";
    if (!p) {
      var known = { MX:1, US:1, CO:1, PE:1, ES:1, AR:1, VE:1, EC:1, DO:1, CL:1, PY:1, UY:1, BO:1, GT:1, HN:1, SV:1, NI:1, CR:1, PA:1 };
      var langs = navigator.languages || [navigator.language || ""];
      for (var i = 0; i < langs.length && !p; i++) {
        var m = String(langs[i]).toUpperCase().match(/-([A-Z]{2})$/);
        /* en-US en un navegador sin zona horaria no es una señal de país.
           Estados Unidos entra por la zona horaria, por ?pais= o por una elección guardada. */
        if (m && known[m[1]] && m[1] !== "US") p = m[1];
      }
    }
  } catch (e) {}
  document.documentElement.dataset.pais = p || "ES";
  try {
    if (new URLSearchParams(location.search).get("tema") === "claro") {
      document.documentElement.dataset.tema = "claro";
    }
  } catch (e2) {}
})();

/* Consentimiento de Google (Privacidad y mensajería / Funding Choices).
   Este cargador es la pieza web del aviso de consentimiento: descarga el
   gestor oficial de Google para esta cuenta (pub-5311145772953700, el mismo
   identificador publicado en ads.txt), que es quien crea window.googlefc,
   muestra el mensaje de consentimiento del RGPD y da servicio al enlace
   «Configurar cookies» del pie (js/app.js llama a
   googlefc.showRevocationMessage). Sin este script, googlefc no existe
   nunca y el panel de preferencias solo puede decir que el gestor no está
   disponible. Ojo: el script por sí solo no muestra ningún aviso; si en la
   cuenta de AdSense no hay un mensaje de consentimiento creado y publicado
   para granjarentable.com, Google responde sin contenido y no se ve nada. */
(function () {
  try {
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://fundingchoicesmessages.google.com/i/pub-5311145772953700?ers=1";
    (document.head || document.documentElement).appendChild(s);
  } catch (eFC) { /* La página sigue disponible si el gestor no carga. */ }
})();
