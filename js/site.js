(function () {
  var GR = window.GR || {};
  var PAISES = window.GR_PAISES || {};
  var root = document.body.getAttribute("data-root") || "";
  var REF_RE = /^(?:[A-Za-z0-9_-]{2,40}|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,24})$/;

  function valid(code) {
    code = String(code || "").toUpperCase();
    return PAISES[code] ? code : "MX";
  }

  var pais = valid(document.documentElement.dataset.pais || "MX");

  function readRef() {
    try {
      var raw = localStorage.getItem("gr_ref");
      if (raw) {
        var o = JSON.parse(raw);
        if (o && o.exp > Date.now() && REF_RE.test(o.code)) return o.code;
      }
    } catch (e) {}
    var m = document.cookie.match(/(?:^|; )gr_ref=([^;]+)/);
    if (m) {
      try {
        var c = decodeURIComponent(m[1]);
        if (REF_RE.test(c)) return c;
      } catch (e2) {}
    }
    return "";
  }

  function saveRef(code) {
    var days = GR.refDays || 30;
    var exp = Date.now() + days * 86400000;
    try { localStorage.setItem("gr_ref", JSON.stringify({ code: code, exp: exp })); } catch (e) {}
    document.cookie = "gr_ref=" + encodeURIComponent(code) + "; Max-Age=" + (days * 86400) + "; Path=/; SameSite=Lax";
  }

  (function captureRef() {
    var q = new URLSearchParams(location.search).get("ref");
    if (q && REF_RE.test(q)) saveRef(q);
  })();

  function usdOf(p) {
    if (!p || !p.envio) return null;
    if (p.moneda === "USD") return p.precio;
    var rate = GR.fx && GR.fx[p.moneda];
    if (!rate) return null;
    return Math.round(p.precio / rate);
  }

  function storeUrl(hash) {
    var u = new URL(root + "ebooks/", location.href);
    var ref = readRef();
    if (ref) u.searchParams.set("ref", ref);
    if (hash) u.hash = String(hash).replace(/^#/, "");
    return u.toString();
  }

  function slug(s) {
    return String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  }

  function fillText(el, text) {
    if (el) el.textContent = text || "";
  }

  function catalogMap() {
    var map = {};
    (window.GR_CATALOGO || []).forEach(function (item) { map[item.id] = item; });
    return map;
  }

  var FICHA_DESTINO = {
    "comedero-tolva": "ebooks/",
    "bebedero-campana": "ebooks/",
    "suplemento": "ebooks/",
    "criadora-calor": "ebooks/",
    "curso-avicultura": "curso.html",
    "ebook-guia-avicultura": "ebooks/",
    "app-pollos-engorde": "app.html"
  };

  function productHref(id) {
    if (FICHA_DESTINO[id]) return root + FICHA_DESTINO[id];
    return root + "ebooks/";
  }

  function waProduct(name) {
    var u = new URL(GR.whatsapp || "https://wa.me/34656267726");
    u.searchParams.set("text", "Hola, escribo desde el sitio de Granja Rentable. Me interesa: " + name);
    return u.toString();
  }

  function usdLabel(moneda, precio, texto) {
    if (moneda === "USD") return texto || ("US$ " + precio);
    var rate = GR.fx && GR.fx[moneda];
    if (!rate) return "";
    return "Unos US$ " + Math.round(precio / rate);
  }

  function paintSku(card, usd, local, meta, nota, badgeText, ctaOpts) {
    fillText(card.querySelector(".js-sku-usd"), usd);
    fillText(card.querySelector(".js-sku-local"), local);
    fillText(card.querySelector(".js-sku-meta"), meta);
    var notaEl = card.querySelector(".js-sku-nota");
    fillText(notaEl, nota);
    if (notaEl) notaEl.hidden = !nota;
    var badge = card.querySelector(".js-sku-badge");
    if (badge) {
      badge.hidden = !badgeText;
      badge.textContent = badgeText || "";
    }
    var usdEl = card.querySelector(".js-sku-usd");
    if (usdEl) {
      var priceLike = /^(Unos |US\$|\$|S\/|Precio |Gratis)/.test(usd || "") || /\d/.test(String(usd || "").slice(0, 8));
      usdEl.classList.toggle("is-note", !!(usd && !priceLike));
    }
    var cta = card.querySelector(".js-sku-cta");
    if (cta && ctaOpts) {
      cta.textContent = ctaOpts.text;
      cta.href = ctaOpts.href;
      if (ctaOpts.store) {
        cta.setAttribute("data-checkout", "");
        if (ctaOpts.hash) cta.setAttribute("data-checkout-hash", ctaOpts.hash);
        else cta.removeAttribute("data-checkout-hash");
      } else {
        cta.removeAttribute("data-checkout");
        cta.removeAttribute("data-checkout-hash");
      }
      cta.classList.toggle("gold", !!ctaOpts.buy);
      cta.classList.toggle("sec", !ctaOpts.buy);
    }
  }

  function applyFeatured() {
    return;
  }

  function ensureAsk(card) {
    var id = card.getAttribute("data-sku");
    var item = catalogMap()[id];
    if (!item) return;
    var nameEl = card.querySelector(".js-sku-name, .js-feat-name");
    var nombre = (nameEl && nameEl.textContent.trim()) || item.nombre;
    var cta = card.querySelector(".js-sku-cta");
    var host = (cta && cta.parentNode) || card;
    var wa = card.querySelector(".js-sku-wa");
    if (!wa) {
      wa = document.createElement("a");
      wa.className = "btn sec js-sku-wa";
      if (cta) cta.insertAdjacentElement("afterend", wa);
      else host.appendChild(wa);
    }
    var alreadyWa = cta && /wa\.me/i.test(cta.getAttribute("href") || "");
    wa.hidden = !!alreadyWa;
    wa.textContent = "Pregunta por WhatsApp";
    wa.href = waProduct(nombre);
    var pay = card.querySelector(".pay-note");
    var buying = cta && cta.hasAttribute("data-checkout");
    if (buying) {
      if (!pay) {
        pay = document.createElement("p");
        pay.className = "pay-note";
        pay.textContent = "Pago seguro con Stripe. No vemos el número de tu tarjeta.";
        wa.insertAdjacentElement("afterend", pay);
      }
      pay.hidden = false;
    } else if (pay) {
      pay.hidden = true;
    }
  }


  function paisRow(id) {
    var book = window.GR_PAIS_CATALOGO;
    if (!book || !book.paises) return null;
    var bucket = book.paises[pais] || book.paises.RESTO;
    if (!bucket || !bucket.productos) return null;
    return bucket.productos[id] || null;
  }

  function paintProximamente(card, item, detalle) {
    var nameEl = card.querySelector(".js-sku-name");
    if (nameEl) nameEl.textContent = item.nombre;
    var href = root + "registro.html?interes=" + encodeURIComponent(item.id);
    var text = "Avísame";
    if (item.checkout === "app") {
      href = root + "app.html";
      text = "Quiero ser tester";
    }
    paintSku(card, "No disponible en tu país", detalle || "Este producto no se vende en el país que elegiste.", "", "", "No disponible en tu país", {
      text: text,
      href: href,
      buy: false,
      store: false
    });
  }

  function paintGratis(card, item) {
    var nameEl = card.querySelector(".js-sku-name");
    if (nameEl) nameEl.textContent = item.nombre;
    paintSku(card, "Gratis", item.resumen || "El curso de este sitio no tiene coste.", "", "", "", {
      text: "Entrar al curso",
      href: root + "curso.html",
      buy: true,
      store: false
    });
  }

  var CAT_LABEL = {
    complementos: "Complementos",
    calefaccion: "Calefacción",
    guias: "Guías",
    app: "App",
    curso: "Curso"
  };

  function catLabel(item) {
    return (item && (item.etiqueta || CAT_LABEL[item.categoria])) || "";
  }

  function mergePaisOffers() {
    (window.GR_CATALOGO || []).forEach(function (item) {
      var row = paisRow(item.id);
      if (!(row && row.estado === "confirmado" && row.texto && row.precio > 0)) return;
      item.offers = item.offers || {};
      var prev = item.offers[pais] || {};
      item.offers[pais] = {
        moneda: row.moneda || prev.moneda,
        precio: row.precio,
        texto: row.texto,
        nota: row.nota || prev.nota || "",
        entrega: row.entrega || prev.entrega || "",
        voltaje: prev.voltaje || "",
        antes: prev.antes || "",
        nombre: prev.nombre || ""
      };
    });
  }

  function chargedOffer(item) {
    if (!item || item.gratis || item.checkout === "curso" || item.checkout === "whatsapp") return null;
    var offer = item.offers && item.offers[pais];
    if (!offer || !(offer.precio > 0) || !offer.texto) return null;
    if (/próximamente/i.test(offer.texto)) return null;
    return offer;
  }

  function priceLines(item, offer, p) {
    var big = offer.texto;
    var ref = "";
    if (offer.moneda !== "USD") {
      var usd = usdLabel(offer.moneda, offer.precio, offer.texto);
      if (usd) ref = usd + " de referencia.";
    }
    var small = ref;
    if (offer.antes) small = (small ? small + " " : "") + "Antes " + offer.antes + ".";
    return { big: big, small: small };
  }

  function renderSoon(map) {
    var list = document.getElementById("soon-list");
    var sec = document.getElementById("proximamente");
    if (!list || !sec) return;
    list.textContent = "";
    var pending = [];
    (window.GR_CATALOGO || []).forEach(function (item) {
      if (!item || item.gratis || item.checkout === "curso" || item.checkout === "app") return;
      if (chargedOffer(item)) return;
      pending.push(item);
    });
    if (!pending.length) {
      sec.hidden = true;
      return;
    }
    sec.hidden = false;
    pending.forEach(function (item) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = productHref(item.id);
      a.textContent = item.nombre;
      li.appendChild(a);
      list.appendChild(li);
    });
    document.querySelectorAll(".pcard-cat").forEach(function (el) {
      var card = el.closest("[data-sku]");
      var item = card && map[card.getAttribute("data-sku")];
      var label = catLabel(item);
      if (label) el.textContent = label;
    });
  }

  function applySkus() {
    mergePaisOffers();
    var map = catalogMap();
    var p = PAISES[pais];
    if (!p) return;
    document.querySelectorAll("[data-sku]").forEach(function (card) {
      var item = map[card.getAttribute("data-sku")];
      if (!item) return;
      try {
      var nameEl = card.querySelector(".js-sku-name");
      var inGrid = card.classList.contains("pcard");
      if (item.gratis || item.checkout === "curso") {
        paintGratis(card, item);
        if (inGrid) card.hidden = true;
        return;
      }
      if (item.checkout === "app") {
        if (inGrid) card.hidden = true;
        if (nameEl) nameEl.textContent = item.nombre;
        paintSku(card, "Gratis", "4 MB · Android 8 o superior · gratis", "", item.resumen || "", "", {
          text: "Descargar para Android",
          href: root + "app.html",
          buy: true,
          store: false
        });
        return;
      }
      var offer = chargedOffer(item);
      if (!offer) {
        if (inGrid) {
          card.hidden = true;
          return;
        }
        var alt = item.altPais && item.altPais[pais];
        if (nameEl) nameEl.textContent = item.nombre;
        if (alt && map[alt]) {
          var msg = (item.ausente && item.ausente[pais]) || ("Hoy no enviamos este producto a " + p.nombre + ".");
          paintSku(card, msg, "En " + p.nombre + " está a la venta: " + map[alt].nombre + ".", "", "", "Otro modelo", {
            text: "Ver el modelo de tu país",
            href: productHref(alt),
            buy: false,
            store: false
          });
        } else {
          paintProximamente(card, item, item.resumen);
        }
        return;
      }
      if (inGrid) card.hidden = false;
      var nombre = offer.nombre || item.nombre;
      if (nameEl) nameEl.textContent = nombre;
      var lines = priceLines(item, offer, p);
      var meta = [offer.voltaje || "", offer.entrega || "", item.capacidad || ""].filter(Boolean).join(" · ");
      var nota = offer.nota || "";
      var fecha = (GR.fx && (offer.moneda === "PEN" ? GR.fx.fechaPEN : GR.fx.fecha)) || "";
      if (offer.moneda !== "USD" && fecha && item.checkout === "store") {
        nota += (nota ? " " : "") + "El dólar es una referencia del " + fecha + ". El cargo es en " + offer.moneda + ".";
      }
      var hash = item.categoria === "complementos" ? "complementos" : "";
      paintSku(card, lines.big, lines.small, meta, nota, "", {
        text: "Ver los ebooks",
        href: storeUrl(hash),
        buy: true,
        store: true,
        hash: hash
      });
      } finally { ensureAsk(card); }
    });
    document.querySelectorAll("section.block").forEach(function (sec) {
      var cards = sec.querySelectorAll(".pcard");
      if (!cards.length) return;
      var visible = false;
      cards.forEach(function (c) { if (!c.hidden) visible = true; });
      sec.hidden = !visible;
    });
    var hero = document.querySelector(".shop-hero");
    if (hero) {
      var copy = hero.querySelector("[data-sku]");
      var hItem = copy && map[copy.getAttribute("data-sku")];
      hero.hidden = !(hItem && chargedOffer(hItem));
    }
    var vacio = document.getElementById("sin-envio");
    if (vacio) {
      if (hero) vacio.hidden = !hero.hidden;
      else {
        var any = false;
        document.querySelectorAll(".pcard[data-sku]").forEach(function (c) { if (!c.hidden) any = true; });
        vacio.hidden = any;
      }
    }
    renderSoon(map);
    var buy = document.querySelector(".js-comprar");
    if (buy) {
      buy.textContent = "Ebooks";
      buy.href = root + "ebooks/";
      buy.removeAttribute("data-checkout");
    }
  }

  function applyPais(code, persist) {
    pais = valid(code);
    document.documentElement.dataset.pais = pais;
    if (persist) {
      try { localStorage.setItem("gr_pais", pais); } catch (e) {}
    }
    var p = PAISES[pais];

    // El contenido y los recursos son comunes a todos los países.
    // El selector conserva el país y emite gr-pais para los enlaces de Amazon.
    // No aplicar aquí el catálogo antiguo: ocultaba bloques según disponibilidad regional.

    document.querySelectorAll("[data-checkout]").forEach(function (a) {
      a.href = storeUrl(a.getAttribute("data-checkout-hash") || "");
    });

    document.querySelectorAll(".js-pais").forEach(function (sel) {
      if (sel.value !== pais && sel.querySelector('option[value="' + pais + '"]')) sel.value = pais;
    });
    document.querySelectorAll(".js-pais-nombre").forEach(function (el) { el.textContent = p.nombre; });

    var ref = readRef();
    var note = document.getElementById("ref-note");
    if (note) {
      if (ref) {
        note.hidden = false;
        note.textContent = ref === "DEMO"
          ? "Código de prueba DEMO guardado en este navegador (30 días). No genera comisión."
          : "Llegaste con la recomendación " + ref + ". La guardamos 30 días. Hoy una compra de ebook no genera comisión.";
      } else note.hidden = true;
    }
    try { window.dispatchEvent(new CustomEvent("gr-pais", { detail: pais })); } catch (ePaisEvt) {}
  }

  document.querySelectorAll(".js-pais").forEach(function (sel) {
    sel.addEventListener("change", function () { applyPais(sel.value, true); });
  });

  var navBtn = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (nav && (location.hash === "#menu" || location.hash === "#fichas")) {
    nav.classList.add("is-open");
    if (navBtn) {
      navBtn.setAttribute("aria-expanded", "true");
      navBtn.textContent = "Cerrar";
    }
  }
  if (nav && location.hash === "#fichas") {
    var fichas = document.getElementById("nav-razas");
    var caja = fichas && fichas.closest(".nav-drop");
    if (caja) {
      caja.classList.add("is-open");
      caja.classList.remove("is-dismissed");
      caja.querySelectorAll(".nav-parent, .nav-redes").forEach(function (b) {
        b.setAttribute("aria-expanded", "true");
      });
    }
  }
  if (navBtn && nav) {
    navBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      navBtn.setAttribute("aria-expanded", open ? "true" : "false");
      navBtn.textContent = open ? "Cerrar" : "Menú";
    });
  }

  if (nav) {
    nav.addEventListener("click", function (ev) {
      var btn = ev.target.closest(".nav-parent, .nav-redes");
      if (btn && nav.contains(btn)) {
        var drop = btn.closest(".nav-drop");
        if (drop) {
          drop.classList.remove("is-dismissed");
          var open = drop.classList.toggle("is-open");
          drop.querySelectorAll(".nav-parent, .nav-redes").forEach(function (b) {
            b.setAttribute("aria-expanded", open ? "true" : "false");
          });
        }
      }
      var enlace = ev.target.closest("a");
      if (enlace && nav.contains(enlace) && window.matchMedia("(max-width: 1039px)").matches) {
        nav.classList.remove("is-open");
        if (navBtn) {
          navBtn.setAttribute("aria-expanded", "false");
          navBtn.textContent = "Menú";
        }
      }
    });
    function cerrarDesplegables(dismiss) {
      nav.querySelectorAll(".nav-drop").forEach(function (drop) {
        drop.classList.remove("is-open");
        if (dismiss) drop.classList.add("is-dismissed");
        else drop.classList.remove("is-dismissed");
        drop.querySelectorAll(".nav-parent, .nav-redes").forEach(function (b) {
          b.setAttribute("aria-expanded", "false");
        });
      });
    }
    function marcarDesplegable(drop, abierto) {
      if (!drop) return;
      drop.querySelectorAll(".nav-parent, .nav-redes").forEach(function (b) {
        b.setAttribute("aria-expanded", abierto ? "true" : "false");
      });
    }
    function soltarDesplegable(ev) {
      var drop = ev.target.closest && ev.target.closest(".nav-drop");
      if (!drop || !nav.contains(drop)) return;
      if (ev.type === "focusin" && ev.target.closest(".nav-redes, .nav-parent")) {
        if (!drop.classList.contains("is-dismissed")) marcarDesplegable(drop, true);
        return;
      }
      drop.classList.remove("is-dismissed");
      marcarDesplegable(drop, true);
    }
    function cerrarSiSale(ev) {
      var drop = ev.target.closest && ev.target.closest(".nav-drop");
      if (!drop || !nav.contains(drop)) return;
      var destino = ev.relatedTarget;
      if (destino && drop.contains(destino)) return;
      if (drop.classList.contains("is-open")) return;
      marcarDesplegable(drop, false);
    }
    function botonVisible(drop) {
      var botones = drop.querySelectorAll(".nav-redes, .nav-parent");
      var i;
      for (i = 0; i < botones.length; i++) {
        if (botones[i].getClientRects().length) return botones[i];
      }
      return botones[0] || null;
    }
    nav.addEventListener("mouseover", soltarDesplegable);
    nav.addEventListener("mouseout", cerrarSiSale);
    nav.addEventListener("focusin", soltarDesplegable);
    nav.addEventListener("focusout", cerrarSiSale);
    document.addEventListener("keydown", function (ev) {
      if (ev.key !== "Escape") return;
      if (nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        cerrarDesplegables(false);
        if (navBtn) {
          navBtn.setAttribute("aria-expanded", "false");
          navBtn.textContent = "Menú";
          navBtn.focus();
        }
        return;
      }
      var activo = document.activeElement;
      var drop = activo && activo.closest && activo.closest(".nav-drop");
      if (!drop || !nav.contains(drop)) drop = nav.querySelector(".nav-drop.is-open");
      var devolver = !!(drop && nav.contains(drop) && (drop.classList.contains("is-open") || (activo && drop.contains(activo))));
      var boton = devolver ? botonVisible(drop) : null;
      cerrarDesplegables(true);
      if (boton) boton.focus();
    });
    document.addEventListener("click", function (ev) {
      if (nav.contains(ev.target)) return;
      cerrarDesplegables(false);
    });
  }

  document.querySelectorAll("[data-social]").forEach(function (a) {
    var k = a.getAttribute("data-social");
    if (k === "youtube" && GR.youtubeUrl) a.href = GR.youtubeUrl;
    if (k === "facebook" && GR.facebookUrl) a.href = GR.facebookUrl;
    if (k === "whatsapp" && GR.whatsapp) a.href = GR.whatsapp;
    if (k === "instagram" && GR.instagramUrl) a.href = GR.instagramUrl;
    if (k === "x" && GR.xUrl) a.href = GR.xUrl;
    if (k === "tiktok") {
      var tiktok = (GR.tiktokUrl || "").trim();
      var itemTiktok = (a.parentElement && a.parentElement.tagName === "LI") ? a.parentElement : a;
      if (tiktok) {
        a.href = tiktok;
        a.hidden = false;
        itemTiktok.hidden = false;
        a.removeAttribute("aria-disabled");
        a.removeAttribute("title");
        var etiquetaTiktok = a.querySelector(".nav-label");
        if (etiquetaTiktok) etiquetaTiktok.textContent = "TikTok";
        else if (/pendiente/i.test(a.textContent || "")) a.textContent = "TikTok";
      } else {
        /* Sin URL no se muestra el hueco ni el texto «pendiente». */
        a.hidden = true;
        itemTiktok.hidden = true;
        a.href = "#tiktok-pendiente";
        a.setAttribute("aria-disabled", "true");
        a.removeAttribute("title");
        a.addEventListener("click", function (ev) { ev.preventDefault(); });
      }
    }
  });

  document.querySelectorAll("[data-app-download]").forEach(function (a) {
    var url = (GR.appUrl || "").trim();
    if (!url) {
      a.setAttribute("aria-disabled", "true");
      a.removeAttribute("download");
      a.addEventListener("click", function (e) { e.preventDefault(); });
    } else {
      a.href = url;
      a.removeAttribute("aria-disabled");
      a.textContent = "Descargar para Android";
      if (/\.apk(?:$|\?)/i.test(url)) {
        var nombre = url.split("/").pop().split("?")[0] || "registro-pollos.apk";
        a.setAttribute("download", nombre);
      } else {
        a.removeAttribute("download");
      }
    }
  });

  var FORM_ERR = {
    sin_consentimiento: "No se guardó: falta marcar la casilla de privacidad.",
    sin_correo: "No se guardó: falta un correo válido.",
    gmail: "No se guardó: la prueba de Google Play solo acepta un correo @gmail.com."
  };

  document.querySelectorAll("form[data-gr-form]").forEach(function (form) {
    var metodo = form.querySelector("[name=metodo_pago]");
    var paypal = form.querySelector("[data-paypal]");
    var endpoint = (GR.formEndpoint || "").trim();
    if (endpoint) form.action = endpoint;
    if (metodo && paypal) {
      var sync = function () { paypal.hidden = metodo.value !== "paypal"; };
      metodo.addEventListener("change", sync);
      sync();
    }
    form.setAttribute("novalidate", "");
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (form.dataset.sending === "1") return;
      var msg = form.querySelector(".form-msg");
      var say = function (t) { if (msg) { msg.textContent = t; } };
      var hp = form.querySelector("[name=_gotcha]");
      if (hp && hp.value) { say("Listo."); return; }
      var nombre = form.querySelector("[name=nombre]");
      var emailEl = form.querySelector("[name=email]");
      var emailVal = emailEl ? emailEl.value.trim() : "";
      if (nombre && !nombre.value.trim()) { say("Escribe tu nombre."); nombre.focus(); return; }
      if (emailEl && !emailVal) { say("Escribe tu correo."); emailEl.focus(); return; }
      if (emailEl && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailVal)) { say("Ese correo no parece válido."); emailEl.focus(); return; }
      var consent = form.querySelector("[name=consentimiento]");
      if (!consent || !consent.checked) {
        say("Para continuar, marca la casilla de privacidad.");
        if (consent) consent.focus();
        return;
      }
      var tipo = form.getAttribute("data-gr-form");
      if (tipo === "beta" && !/@gmail\.com$/i.test(emailVal)) {
        say("Para la prueba de Google Play el correo tiene que ser de Gmail (@gmail.com).");
        if (emailEl) emailEl.focus();
        return;
      }
      if (tipo === "afiliado" && metodo && metodo.value === "paypal") {
        var pay = form.querySelector("[name=paypal]");
        if (!pay || !pay.value.trim()) {
          say("Escribe el correo de PayPal donde quieres el pago.");
          if (pay) pay.focus();
          return;
        }
      }
      if (tipo === "lead") {
        var fecha = form.querySelector("[name=fecha_inicio]");
        if (!fecha || !/^\d{4}-\d{2}-\d{2}$/.test(fecha.value)) {
          say("Elige el día en que pones los huevos.");
          if (fecha) fecha.focus();
          return;
        }
        var interesLead = form.querySelector("[name=interes]");
        if (interesLead) interesLead.value = "checklist " + fecha.value;
      }
      if (!endpoint) {
        say("Ahora mismo el formulario no puede enviar los datos. No salió nada de este navegador. Si te urge, escríbenos por WhatsApp.");
        return;
      }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      data.pais = pais;
      data.ref = readRef();
      data.origen = "test" === new URLSearchParams(location.search).get("origen") ? "test" : location.href;
      data.consentimiento = "si";
      if (!data._gotcha) data._gotcha = "";
      say("Enviando…");
      var btn = form.querySelector("[type=submit]");
      form.dataset.sending = "1";
      if (btn) btn.disabled = true;
      postToSheet(endpoint, data).then(function () {
        if (tipo === "afiliado") {
          say("Listo. Te anotamos en la lista de espera. Cuando el seguimiento del cobro esté activo, te escribimos. Hoy una compra todavía no genera comisión.");
        } else if (tipo === "beta") {
          say("Listo. Anotamos tu Gmail para avisarte cuando la prueba de Google Play esté abierta. Si hay plaza, te escribimos. La versión 1.0.10 ya se descarga en esta página.");
        } else if (tipo === "lead") {
          var iso = "";
          var fechaEl = form.querySelector("[name=fecha_inicio]");
          if (fechaEl) iso = fechaEl.value;
          entregarLista(msg, iso);
        } else if (tipo === "hojas") {
          if (msg) {
            msg.textContent = "Listo. Aquí tienes tus 5 hojas de registro: ";
            var enlaceHojas = document.createElement("a");
            enlaceHojas.href = "hojas/1-granja-rentable-5-hojas-de-registro.pdf";
            enlaceHojas.textContent = "descargar el PDF";
            enlaceHojas.setAttribute("download", "");
            msg.appendChild(enlaceHojas);
            msg.appendChild(document.createTextNode(". Imprímelas y empieza hoy."));
            setTimeout(function () { try { enlaceHojas.click(); } catch (errDescarga) {} }, 400);
          }
        } else {
          say("Listo. Guardamos tu registro. Te escribimos a ese correo cuando haya novedad.");
        }
        form.reset();
        if (metodo && paypal) paypal.hidden = metodo.value !== "paypal";
      }).catch(function (err) {
        say(FORM_ERR[err && err.code] || "No se pudo enviar. Revisa tu conexión o escríbenos por WhatsApp.");
        form.dataset.sending = "";
        if (btn) btn.disabled = false;
      });
    });
  });

  var interes = new URLSearchParams(location.search).get("interes");
  if (interes) {
    var aviso = document.getElementById("interes-envio");
    if (aviso) {
      aviso.hidden = false;
      if (interes !== "envio") aviso.textContent = "Anotamos tu interés. Déjanos el correo y te escribimos cuando haya novedad.";
    }
    var regForm = document.querySelector("form[data-gr-form]");
    if (regForm && !regForm.querySelector("[name=interes]")) {
      var hid = document.createElement("input");
      hid.type = "hidden";
      hid.name = "interes";
      hid.value = interes;
      regForm.appendChild(hid);
    }
  }

  function entregarLista(msg, iso) {
    if (!msg || !window.GR_lista) {
      if (msg) msg.textContent = "Listo. Guardamos tu correo.";
      return;
    }
    msg.textContent = "";
    msg.appendChild(document.createTextNode("Listo. Tu lista y tu calendario: "));
    var txt = document.createElement("a");
    txt.href = URL.createObjectURL(new Blob([window.GR_lista.texto(iso)], { type: "text/plain;charset=utf-8" }));
    txt.download = "lista-granja-rentable.txt";
    txt.textContent = "Descargar lista";
    msg.appendChild(txt);
    var cal = window.GR_lista.ics(iso);
    if (cal) {
      msg.appendChild(document.createTextNode(" · "));
      var a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([cal], { type: "text/calendar;charset=utf-8" }));
      a.download = "incubacion-gallina.ics";
      a.textContent = "Descargar calendario";
      msg.appendChild(a);
    }
  }

  function postToSheet(endpoint, data) {
    return fetch(endpoint, {
      method: "POST",
      redirect: "follow",
      headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify(data)
    }).then(function (r) {
      return r.text().then(function (t) {
        var body = {};
        try { body = JSON.parse(t); } catch (e) { body = {}; }
        if (!r.ok || !body || body.ok !== true) {
          var err = new Error((body && body.error) || "post");
          err.code = body && body.error;
          throw err;
        }
      });
    });
  }

  var refBox = document.getElementById("ref-ejemplo");
  if (refBox) {
    refBox.textContent = (GR.siteUrl || "https://granjarentable.com") + "/?ref=TUCODIGO";
  }

  (function addToolNav() {
    var barra = document.getElementById("site-nav");
    if (!barra || document.getElementById("nav-herramientas")) return;
    var drop = document.createElement("div");
    drop.className = "nav-drop";
    drop.innerHTML = '<div class="nav-row">' +
      '<button class="nav-redes nav-tools" type="button" aria-expanded="false" aria-controls="nav-herramientas">' +
      '<span class="nav-ico"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M6 8h8v8H6zm12 0h8v8h-8zM6 20h8v6H6zm12 0h8v6h-8z"/></svg></span>' +
      '<span class="nav-label">Herramientas</span></button>' +
      '<button class="nav-parent nav-more" type="button" aria-expanded="false" aria-controls="nav-herramientas" aria-label="Calculadora, enfermedades y juegos"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M6 8.5 12 15l6-6.5H6z"/></svg></button>' +
      '</div><div class="nav-sub" id="nav-herramientas"></div>';
    var sub = drop.querySelector("#nav-herramientas");
    function enlace(href, html, actual) {
      var full = root + href;
      var a = barra.querySelector('a[href="' + full + '"]') || barra.querySelector('a[href$="' + href + '"]');
      if (!a) {
        a = document.createElement("a");
        a.href = full;
      }
      if (html) a.innerHTML = html;
      if (actual) a.setAttribute("aria-current", "page");
      sub.appendChild(a);
      return a;
    }
    var ruta = location.pathname || "";
    enlace(
      "calculadora.html",
      '<span class="nav-ico"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M8 3.5h16a2.5 2.5 0 0 1 2.5 2.5v20a2.5 2.5 0 0 1-2.5 2.5H8A2.5 2.5 0 0 1 5.5 26V6A2.5 2.5 0 0 1 8 3.5zM10 7.2h12v4.6H10V7.2zM10 14.2h4v4h-4v-4zm6 0h4v4h-4v-4zM10 20.2h4v4h-4v-4zm6 0h4v4h-4v-4z"/></svg></span><span class="nav-label">Calculadora</span>',
      /\/calculadora(?:\.html)?\/?$/.test(ruta)
    );
    enlace(
      "enfermedades.html",
      '<span class="nav-ico"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="11" fill="none" stroke="currentColor" stroke-width="2.2"/><path fill="currentColor" d="M14.2 8.2h3.6v6h6v3.6h-6v6h-3.6v-6h-6v-3.6h6z"/></svg></span><span class="nav-label">Enfermedades</span>',
      /\/enfermedades(?:\.html|\/)/.test(ruta)
    );
    var juegos = enlace("juegos.html", "", /\/juegos(?:\.html)?\/?$/.test(ruta));
    if (!juegos.querySelector(".nav-label")) {
      juegos.innerHTML = '<span class="nav-ico"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M13.2 4h12.2v8.6L14.2 28 4 17.6V8.8L8.6 4h4.6zm8.4 6.2a2.1 2.1 0 1 1-4.2 0 2.1 2.1 0 0 1 4.2 0z"/></svg></span><span class="nav-label">Juegos</span>';
    }
    var appLink = barra.querySelector('a[href$="app.html"]');
    if (appLink) barra.insertBefore(drop, appLink);
    else barra.appendChild(drop);
  })();

  document.querySelectorAll(".foot-brand").forEach(function (p) {
    if ((p.textContent || "").trim() !== "Sitio") return;
    var ul = p.parentElement && p.parentElement.querySelector("ul");
    if (!ul) return;
    [
      ["calculadora.html", "Calculadora de rentabilidad"],
      ["calculadoras.html", "Calculadoras"],
      ["razas.html", "Líneas de aves"],
      ["lista.html", "Lista y calendario"],
      ["cuenta.html", "Mi cuenta"],
      ["enfermedades.html", "Enfermedades"],
      ["faq.html", "Preguntas frecuentes"],
      ["guias.html", "Guías"],
      ["juegos.html", "Juegos"]
    ].forEach(function (pair) {
      var href = root + pair[0];
      if (ul.querySelector('a[href="' + href + '"]')) return;
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = href;
      a.textContent = pair[1];
      li.appendChild(a);
      ul.appendChild(li);
    });
  });

  document.querySelectorAll("[data-yt-list]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      if (btn.querySelector("iframe")) return;
      var list = btn.getAttribute("data-yt-list") || "";
      if (!/^UU[\w-]{10,}$/.test(list)) return;
      var frame = document.createElement("iframe");
      frame.src = "https://www.youtube-nocookie.com/embed/videoseries?list=" + encodeURIComponent(list);
      frame.title = "Canal de YouTube de Granja Rentable";
      frame.setAttribute("allow", "autoplay; encrypted-media; picture-in-picture");
      frame.allowFullscreen = true;
      btn.textContent = "";
      btn.appendChild(frame);
    });
  });

  (function cargarCuenta() {
    if (window.GRAuth) return;
    var s = document.createElement("script");
    s.src = root + "js/auth.js";
    try {
      var source = document.currentScript;
      var version = source && source.src && new URL(source.src, document.baseURI).searchParams.get("v");
      if (version) s.src += "?v=" + encodeURIComponent(version);
    } catch (e) {}
    document.body.appendChild(s);
  })();

  function writeProductJsonLd() {
    var prev = document.getElementById("product-jsonld");
    if (prev) prev.remove();
    var box = document.querySelector(".pdp-buy[data-sku]");
    if (!box) return;
    var item = catalogMap()[box.getAttribute("data-sku")];
    var offer = chargedOffer(item);
    if (!offer || !offer.moneda) return;
    var site = (GR.siteUrl || "https://granjarentable.com").replace(/\/$/, "");
    var data = {
      "@context": "https://schema.org",
      "@type": "Product",
      "name": (offer.nombre || item.nombre),
      "description": item.resumen || "",
      "sku": item.id,
      "url": site + "/producto/" + item.id + ".html",
      "seller": { "@type": "Organization", "name": "Granja Rentable", "url": site + "/" },
      "offers": {
        "@type": "Offer",
        "price": String(offer.precio),
        "priceCurrency": offer.moneda,
        "url": site + "/producto/" + item.id + ".html",
        "availability": "https://schema.org/InStock"
      }
    };
    if (item.imagen) data.image = site + "/" + String(item.imagen).replace(/^\//, "");
    var s = document.createElement("script");
    s.id = "product-jsonld";
    s.type = "application/ld+json";
    s.textContent = JSON.stringify(data);
    document.head.appendChild(s);
  }

  /* Abrir los ASIN de Amazon.com con la interfaz española si Amazon la ofrece.
     No redirigir ASIN a otros dominios sin verificar disponibilidad ni tag local. */
  function prepararAmazonEspanol() {
    document.querySelectorAll('a[href*="amazon.com/dp/"]').forEach(function (enlace) {
      try {
        var url = new URL(enlace.href, location.href);
        if (!/^(?:www\.)?amazon\.com$/i.test(url.hostname)) return;
        if (!/^\/dp\/[A-Z0-9]{10}\/?$/i.test(url.pathname)) return;
        if (!url.searchParams.get("tag")) return;
        url.searchParams.set("language", "es_US");
        enlace.href = url.href;
        enlace.target = "_blank";
        ["sponsored", "nofollow", "noopener", "noreferrer"].forEach(function (valor) {
          enlace.relList.add(valor);
        });
        if (!enlace.title) enlace.title = "Amazon.com (Estados Unidos). Consulta el envío a tu país y el precio actual.";
      } catch (err) {}
    });
  }
  prepararAmazonEspanol();
  applyPais(pais, false);
  window.GR_estado = function () {
    return { pais: pais, ref: readRef(), ebooks: storeUrl() };
  };

  function formatoEs(n, decimales) {
    var v = Math.abs(Number(n));
    var texto = decimales ? v.toFixed(decimales) : String(Math.round(v));
    var partes = texto.split(".");
    partes[0] = partes[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    return (n < 0 ? "-" : "") + partes.join(",");
  }

  // Referencia de merchandising: BCE, 27-11-2026, cotizaciones por euro.
  // No es el cambio que aplica la plataforma de pago; conservar la fecha visible.
  var fxMerch = { MXN: 21.3794 / 1.0957, EUR: 1 / 1.0957, fecha: "27 de noviembre de 2026" };

  function textoEquivalenteUsd(usd, esMerch) {
    var fx = esMerch ? fxMerch : (GR.fx || {});
    var mxn = Number(fx.MXN);
    var eur = Number(fx.EUR);
    if (!(usd > 0) || !(mxn > 0) || !(eur > 0)) return "";
    var fecha = fx.fecha ? " Tipo de cambio del " + fx.fecha + "." : "";
    return "Unos " + formatoEs(usd * mxn, 0) + " MXN · " + formatoEs(usd * eur, 2) + " €." + fecha + (esMerch
      ? " Referencia sin envío ni impuestos."
      : " El cargo sigue en USD.");
  }

  function usdDesdeTexto(texto) {
    var m = String(texto || "").match(/(\d{1,3}(?:\.\d{3})*,\d{2}|\d+(?:\.\d{1,2})?)\s*USD/i);
    if (!m) return null;
    var raw = m[1];
    if (raw.indexOf(",") !== -1) raw = raw.replace(/\./g, "").replace(",", ".");
    var n = Number(raw);
    return n > 0 ? n : null;
  }

  function quitarNotaFx(ancla) {
    var siguiente = ancla.nextElementSibling;
    if (siguiente && siguiente.classList.contains("js-fx")) siguiente.remove();
    var interna = ancla.querySelector(".js-fx");
    if (interna) interna.remove();
  }

  function pintarPrecioUsd(ancla) {
    if (!ancla || ancla.classList.contains("js-fx") || ancla.hasAttribute("data-fx-eur")) return;
    var usd = usdDesdeTexto(ancla.textContent);
    if (!(usd > 0)) {
      quitarNotaFx(ancla);
      return;
    }
    var esMerch = typeof ancla.closest === "function" && Boolean(ancla.closest(".merch-info, .gr-merch-precio"));
    var nota = textoEquivalenteUsd(usd, esMerch);
    if (!nota) return;
    var destino = ancla.querySelector(".js-fx");
    if (!destino && ancla.nextElementSibling && ancla.nextElementSibling.classList.contains("js-fx")) {
      destino = ancla.nextElementSibling;
    }
    if (!destino) {
      if (ancla.tagName === "P" || ancla.tagName === "DIV") {
        destino = document.createElement("p");
        destino.className = "js-fx merch-fx precio-aprox";
        ancla.insertAdjacentElement("afterend", destino);
      } else {
        destino = document.createElement("small");
        destino.className = "js-fx";
        ancla.appendChild(destino);
      }
    }
    destino.textContent = nota;
  }

  // Importes en euros (membresía, Premium): equivalente en dólares y pesos mexicanos.
  function eurDesdeTexto(texto) {
    var m = String(texto || "").match(/(\d+(?:,\d{1,2})?)\s*€/);
    if (!m) return null;
    var n = Number(m[1].replace(",", "."));
    return n > 0 ? n : null;
  }

  function textoEquivalenteEur(eur, corto) {
    var fx = GR.fx || {};
    var porEur = Number(fx.USD_POR_EUR);
    var mxn = Number(fx.MXN_POR_EUR);
    if (!(eur > 0) || !(porEur > 0) || !(mxn > 0)) return "";
    var usd = eur * porEur;
    var base = "unos " + formatoEs(usd, 2) + " US$ · " + formatoEs(eur * mxn, 0) + " MXN";
    if (corto) return " (" + base + "; precio final en la plataforma)";
    return "Unos " + formatoEs(usd, 2) + " US$ · " + formatoEs(eur * mxn, 0) + " MXN. Tipo de cambio del BCE del " + (fx.fecha || "") + ". El cobro sigue en euros.";
  }

  function pintarPrecioEur(ancla) {
    if (!ancla || ancla.classList.contains("js-fx")) return;
    var eur = eurDesdeTexto(ancla.textContent);
    if (!(eur > 0)) return;
    var inline = ancla.tagName === "SPAN";
    var nota = textoEquivalenteEur(eur, inline);
    if (!nota) return;
    var destino = ancla.nextElementSibling && ancla.nextElementSibling.classList.contains("js-fx") ? ancla.nextElementSibling : null;
    if (!destino) {
      destino = document.createElement(inline ? "small" : "p");
      destino.className = inline ? "js-fx" : "js-fx precio-aprox";
      ancla.insertAdjacentElement("afterend", destino);
    }
    destino.textContent = nota;
    if (inline && GR.fx.fecha) destino.title = "Tipo de cambio del BCE del " + GR.fx.fecha + ".";
  }

  function pintarEquivalentesEur() {
    document.querySelectorAll("[data-fx-eur]").forEach(pintarPrecioEur);
  }

  function pintarEquivalentes() {
    pintarEquivalentesEur();
    document.querySelectorAll("[data-fx-usd], .merch-info > p:not(.js-fx), p.precio, .gr-merch-precio, .gr-venta-ebook .gr-venta-precio, .banner-ebook-precio").forEach(pintarPrecioUsd);
  }

  window.GR_pintarPrecioUsd = pintarPrecioUsd;
  if (typeof document.querySelectorAll === "function") {
    if (document.readyState === "loading" && document.addEventListener) document.addEventListener("DOMContentLoaded", pintarEquivalentes);
    else pintarEquivalentes();
  }
})();

/* === Panel: registro de visitas e intenciones de pago (sin cookies) ===
   Una fila por página vista en public.visitas y una por clic en un enlace
   de pago o en un WhatsApp de consulta en public.intenciones_compra.
   Sin IP, sin huella, sin datos personales: solo ruta, dominio de origen y país.
   Si las tablas aún no existen (migración 20261020193000_panel.sql sin correr),
   los envíos fallan en silencio y la web ni se entera.
   También inyecta la baliza de Cloudflare Web Analytics si hay token en
   js/config.js (GR.analitica.cfToken); sin token no carga nada. */
(function () {
  try {
    var GR = window.GR || {};
    var com = GR.comunidad || {};
    var SB = (com.supabaseUrl || "").replace(/\/+$/, "");
    var KEY = com.supabaseAnonKey || "";
    var ruta = location.pathname || "/";

    function pais() {
      try {
        var p = (localStorage.getItem("gr_pais") || "").toUpperCase();
        return /^[A-Z]{2}$/.test(p) ? p : null;
      } catch (e) { return null; }
    }

    function enviar(tabla, datos) {
      if (!SB || !KEY) return;
      try {
        fetch(SB + "/rest/v1/" + tabla, {
          method: "POST",
          credentials: "omit",
          keepalive: true,
          headers: {
            "apikey": KEY,
            "Authorization": "Bearer " + KEY,
            "Content-Type": "application/json",
            "Prefer": "return=minimal"
          },
          body: JSON.stringify(datos)
        }).catch(function () {});
      } catch (e) {}
    }

    /* Cloudflare Web Analytics: solo si pablo pegó el token en config.js. */
    var cfToken = (GR.analitica && GR.analitica.cfToken) || "";
    if (cfToken) {
      var cf = document.createElement("script");
      cf.defer = true;
      cf.src = "https://static.cloudflareinsights.com/beacon.min.js";
      cf.setAttribute("data-cf-beacon", JSON.stringify({ token: cfToken }));
      (document.head || document.documentElement).appendChild(cf);
    }

    /* El panel no se cuenta a sí mismo. */
    if (ruta === "/panel.html" || ruta === "/panel") return;

    var refHost = "";
    try { refHost = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    if (refHost === location.hostname) refHost = "";

    function visita() {
      enviar("visitas", { ruta: ruta, referer: refHost || null, pais: pais() });
    }
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", visita);
    } else {
      visita();
    }

    /* Intención de pago: clic en un enlace de pago o en WhatsApp.
       No se frena la navegación: el envío va con keepalive y en segundo plano. */
    document.addEventListener("click", function (ev) {
      var t = ev.target && ev.target.closest ? ev.target.closest("a, button[data-stripe-ebook]") : null;
      if (!t || t.disabled) return;
      var ebook = t.getAttribute("data-stripe-ebook");
      if (ebook) {
        var casilla = document.querySelector('[data-ebook-check="' + ebook + '"]');
        if (!casilla || !casilla.checked) return;
      }
      var href = t.href || "";
      var esPago = !!ebook || t.hasAttribute("data-checkout") || t.classList.contains("js-comprar");
      var esWhats = href.indexOf("wa.me/") > -1;
      var esAmazon = /^https:\/\/(?:www\.)?amazon\.(?:com|es)\/dp\/[A-Z0-9]{10}/i.test(href);
      if (!esPago && !esWhats && !esAmazon) return;

      var producto = "";
      var canal = "";
      if (esAmazon) {
        canal = "tienda";
        var asin = (href.match(/\/dp\/([A-Z0-9]{10})/i) || [])[1] || "";
        var card = t.closest(".gr-venta-card, .t-card, .pdp-buy");
        var titulo = card && card.querySelector(".gr-venta-nombre, h3, .pdp-titulo");
        producto = "Amazon " + asin + (titulo ? " - " + titulo.textContent.trim() : "");
      } else if (esPago) {
        canal = "tienda";
        producto = ebook || t.getAttribute("data-producto") || "Pago";
      } else {
        canal = "whatsapp";
        var m = /[?&]text=([^&]+)/.exec(href);
        var texto = "";
        try { texto = m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : ""; } catch (e) {}
        var mi = /Me interesa:\s*(.+)$/.exec(texto);
        producto = mi ? mi[1].trim() : "Consulta por WhatsApp";
      }
      producto = producto.slice(0, 140);
      if (!producto) return;

      enviar("intenciones_compra", {
        producto: producto, canal: canal, ruta: ruta, pais: pais()
      });

      /* Aviso al correo vía la aplicación de formularios (Apps Script):
         solo surte efecto con el Codigo.gs actualizado (tipo «compra»). */
      var endpoint = (GR.formEndpoint || "").trim();
      if (endpoint && !ebook && !esAmazon) {
        try {
          var cuerpo = new URLSearchParams({
            tipo: "compra", interes: producto, origen: ruta
          });
          if (navigator.sendBeacon) {
            navigator.sendBeacon(endpoint, cuerpo);
          } else {
            fetch(endpoint, { method: "POST", body: cuerpo, keepalive: true, mode: "no-cors" }).catch(function () {});
          }
        } catch (e) {}
      }
    }, true);
  } catch (e) {}
})();

