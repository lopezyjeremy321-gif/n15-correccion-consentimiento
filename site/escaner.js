/* N15 · escáner gratuito de consentimiento (1 página). Código: https://github.com/lopezyjeremy321-gif/n15-correccion-consentimiento (MIT). Generado por scripts/build_site.py. */
(function () {
"use strict";
var N15_FIRMAS = {"version": "2026-12-02", "nota": "Dominios, rutas y cookies públicas de cada proveedor. categoria: analitica | publicidad. Una petición cuenta si su host termina en uno de los dominios (y, si hay rutas, si la ruta empieza por una de ellas).", "proveedores": [{"id": "google_analytics", "nombre": "Google Analytics 4 / Tag Manager", "categoria": "analitica", "dominios": ["googletagmanager.com", "google-analytics.com", "analytics.google.com"], "cookies": ["_ga", "_ga_*", "_gid", "_gat*"]}, {"id": "google_ads", "nombre": "Google Ads / DoubleClick", "categoria": "publicidad", "dominios": ["googleadservices.com", "googlesyndication.com", "doubleclick.net", "google.com/pagead", "google.com/ccm", "adservice.google.com"], "cookies": ["_gcl_au", "_gcl_aw", "IDE", "test_cookie"]}, {"id": "meta", "nombre": "Meta Pixel (Facebook/Instagram)", "categoria": "publicidad", "dominios": ["connect.facebook.net", "facebook.com/tr", "facebook.com/privacy_sandbox"], "cookies": ["_fbp", "_fbc", "fr"]}, {"id": "tiktok", "nombre": "TikTok Pixel", "categoria": "publicidad", "dominios": ["analytics.tiktok.com", "analytics-sg.tiktok.com", "business-api.tiktok.com"], "cookies": ["_ttp", "_tt_enable_cookie", "ttcsid*", "ttwid"]}, {"id": "microsoft_ads", "nombre": "Microsoft Advertising (UET)", "categoria": "publicidad", "dominios": ["bat.bing.com", "bat.bing.net"], "cookies": ["_uetsid", "_uetvid", "MUID"]}, {"id": "clarity", "nombre": "Microsoft Clarity", "categoria": "analitica", "dominios": ["clarity.ms"], "cookies": ["_clck", "_clsk", "CLID"]}, {"id": "hotjar", "nombre": "Hotjar", "categoria": "analitica", "dominios": ["hotjar.com", "hotjar.io"], "cookies": ["_hjSession*", "_hjSessionUser*", "_hjid"]}, {"id": "linkedin", "nombre": "LinkedIn Insight", "categoria": "publicidad", "dominios": ["snap.licdn.com", "px.ads.linkedin.com"], "cookies": ["li_fat_id", "lidc", "bcookie"]}, {"id": "pinterest", "nombre": "Pinterest Tag", "categoria": "publicidad", "dominios": ["ct.pinterest.com", "s.pinimg.com/ct"], "cookies": ["_pin_unauth", "_pinterest_ct_ua"]}, {"id": "snapchat", "nombre": "Snap Pixel", "categoria": "publicidad", "dominios": ["sc-static.net", "tr.snapchat.com"], "cookies": ["_scid", "_sctr"]}, {"id": "x_ads", "nombre": "X (Twitter) Ads", "categoria": "publicidad", "dominios": ["static.ads-twitter.com", "analytics.twitter.com", "ads-api.twitter.com"], "cookies": ["muc_ads", "personalization_id"]}, {"id": "criteo", "nombre": "Criteo", "categoria": "publicidad", "dominios": ["criteo.com", "criteo.net"], "cookies": ["cto_bundle"]}, {"id": "taboola", "nombre": "Taboola", "categoria": "publicidad", "dominios": ["taboola.com"], "cookies": ["t_gid"]}, {"id": "outbrain", "nombre": "Outbrain", "categoria": "publicidad", "dominios": ["outbrain.com"], "cookies": ["obuid"]}, {"id": "klaviyo", "nombre": "Klaviyo", "categoria": "publicidad", "dominios": ["static.klaviyo.com", "a.klaviyo.com"], "cookies": ["__kla_id"]}, {"id": "hubspot", "nombre": "HubSpot", "categoria": "publicidad", "dominios": ["js.hs-scripts.com", "js.hs-analytics.net", "track.hubspot.com", "js.hsadspixel.net"], "cookies": ["hubspotutk", "__hstc", "__hssc"]}, {"id": "yandex", "nombre": "Yandex Metrica", "categoria": "analitica", "dominios": ["mc.yandex.ru", "mc.yandex.com"], "cookies": ["_ym_uid", "_ym_d"]}, {"id": "segment", "nombre": "Segment", "categoria": "analitica", "dominios": ["cdn.segment.com", "api.segment.io"], "cookies": ["ajs_anonymous_id"]}, {"id": "mixpanel", "nombre": "Mixpanel", "categoria": "analitica", "dominios": ["mixpanel.com", "mxpnl.com"], "cookies": ["mp_*"]}, {"id": "amplitude", "nombre": "Amplitude", "categoria": "analitica", "dominios": ["amplitude.com"], "cookies": ["AMP_*"]}], "cmp": [{"id": "onetrust", "nombre": "OneTrust", "dominios": ["cookielaw.org", "onetrust.com"], "aceptar": "#onetrust-accept-btn-handler", "rechazar": "#onetrust-reject-all-handler", "config": "#onetrust-pc-btn-handler"}, {"id": "cookiebot", "nombre": "Cookiebot", "dominios": ["cookiebot.com", "cookiebot.eu"], "aceptar": "#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll", "rechazar": "#CybotCookiebotDialogBodyButtonDecline", "config": "#CybotCookiebotDialogBodyLevelButtonCustomize"}, {"id": "didomi", "nombre": "Didomi", "dominios": ["privacy-center.org"], "aceptar": "#didomi-notice-agree-button", "rechazar": "#didomi-notice-disagree-button", "config": "#didomi-notice-learn-more-button"}, {"id": "usercentrics", "nombre": "Usercentrics", "dominios": ["usercentrics.eu"], "aceptar": "[data-testid=uc-accept-all-button]", "rechazar": "[data-testid=uc-deny-all-button]", "config": "[data-testid=uc-more-button]"}, {"id": "cookieyes", "nombre": "CookieYes", "dominios": ["cdn-cookieyes.com"], "aceptar": ".cky-btn-accept", "rechazar": ".cky-btn-reject", "config": ".cky-btn-customize"}, {"id": "osano", "nombre": "Osano", "dominios": ["osano.com"], "aceptar": ".osano-cm-accept-all", "rechazar": ".osano-cm-denyAll", "config": ".osano-cm-manage"}, {"id": "iubenda", "nombre": "iubenda", "dominios": ["iubenda.com"], "aceptar": ".iubenda-cs-accept-btn", "rechazar": ".iubenda-cs-reject-btn", "config": ".iubenda-cs-customize-btn"}, {"id": "complianz", "nombre": "Complianz", "dominios": [], "aceptar": ".cmplz-accept", "rechazar": ".cmplz-deny", "config": ".cmplz-view-preferences"}], "texto": {"aceptar": "^\\s*(?:¡\\s*)?(aceptar|acepto|accept|allow|agree|permitir|de acuerdo|ok|got it|entendido)\\b", "rechazar": "(rechaz|reject|decline|deny|deneg|solo (las )?(cookies )?necesarias|only (strictly )?necessary|necessary only|no acepto|continuar sin aceptar|continue without)", "config": "(configur|preferencias|settings|customi[sz]|manage|gestionar|elegir|opciones|options|more choices)", "no_vender": "(do not sell|don.t sell|your privacy choices|no vender|tus opciones de privacidad|limit the use of my sensitive)"}};
var N15_TEXTOS = {"nota": "Títulos y arreglos de cada hallazgo. Tomados de PP10 (consent_check/analisis.py) más sin_banner. Los usan motor.py y escaner.js.", "hallazgos": {"antes": {"titulo": {"es": "Trackers de marketing antes de cualquier elección", "en": "Marketing trackers before any choice"}, "arreglo": {"es": "Cargar Google, Meta y TikTok solo desde el gestor de consentimiento (GTM con activadores de consentimiento o bloqueo del CMP), nunca en el HTML de la página.", "en": "Load Google, Meta and TikTok only through the consent manager (GTM consent triggers or CMP blocking), never directly in the page HTML."}}, "rechazo": {"titulo": {"es": "Después de «rechazar» siguen los trackers", "en": "Trackers still present after “reject”"}, "arreglo": {"es": "Que «rechazar» deje el Consent Mode en denied y que las etiquetas de Meta/TikTok tengan la condición de consentimiento de marketing.", "en": "Make “reject” keep Consent Mode denied and put a marketing-consent condition on the Meta/TikTok tags."}}, "capa": {"titulo": {"es": "No hay «Rechazar» en la primera capa del banner", "en": "No “Reject” on the banner’s first layer"}, "arreglo": {"es": "Poner «Rechazar todo» junto a «Aceptar todo» en la primera pantalla del banner (lo exigen la AEPD y el CEPD).", "en": "Put “Reject all” next to “Accept all” on the banner’s first screen (required by the Spanish AEPD and the EDPB)."}}, "desigual": {"titulo": {"es": "«Aceptar» destaca más que «Rechazar»", "en": "“Accept” stands out more than “Reject”"}, "arreglo": {"es": "Mismo tamaño, mismo estilo y misma visibilidad para aceptar y rechazar.", "en": "Same size, style and visibility for accept and reject."}}, "cm_falta": {"titulo": {"es": "Consent Mode no está configurado", "en": "Consent Mode is not set up"}, "arreglo": {"es": "Añadir gtag('consent','default',…) con las cuatro señales en denied antes de cualquier etiqueta de Google.", "en": "Add gtag('consent','default',…) with the four signals denied before any Google tag."}}, "cm_v2": {"titulo": {"es": "Consent Mode incompleto: faltan las señales v2", "en": "Consent Mode incomplete: v2 signals missing"}, "arreglo": {"es": "Añadir ad_user_data y ad_personalization (obligatorias para usar audiencias de Google en el EEE desde marzo de 2024).", "en": "Add ad_user_data and ad_personalization (required for Google audience features in the EEA since March 2024)."}}, "cm_concedido": {"titulo": {"es": "Consent Mode concede por defecto", "en": "Consent Mode grants by default"}, "arreglo": {"es": "Por defecto, las cuatro señales en denied; solo el clic del visitante las cambia a granted.", "en": "Default all four signals to denied; only the visitor’s click changes them to granted."}}, "gpc": {"titulo": {"es": "Se ignora la señal GPC del navegador", "en": "The browser’s GPC signal is ignored"}, "arreglo": {"es": "Leer navigator.globalPrivacyControl y, si es true, dejar la publicidad denegada y no cargar Meta ni TikTok (California y otros estados lo exigen).", "en": "Read navigator.globalPrivacyControl and, when true, keep advertising denied and don’t load Meta or TikTok (required in California and other states)."}}, "no_vender": {"titulo": {"es": "Falta el enlace «No vender ni compartir mis datos»", "en": "No “Do Not Sell or Share” link"}, "arreglo": {"es": "Añadir en el pie un enlace «No vender ni compartir mis datos personales» que desactive la publicidad.", "en": "Add a “Do Not Sell or Share My Personal Information” footer link that turns advertising off."}}, "sin_banner": {"titulo": {"es": "Hay trackers de marketing y no se ve ningún banner de consentimiento", "en": "Marketing trackers load and no consent banner is visible"}, "arreglo": {"es": "Instalar un gestor de consentimiento (CMP) con «Aceptar» y «Rechazar» en la primera capa y bloquear las etiquetas hasta la elección.", "en": "Install a consent manager (CMP) with “Accept” and “Reject” on the first layer and block the tags until the visitor chooses."}}}};
var N15_CSS = ":host{all:initial}.p{position:fixed;z-index:2147483647;top:12px;right:12px;width:min(440px,calc(100vw - 24px));max-height:calc(100vh - 24px);overflow:auto;box-sizing:border-box;background:#fffdf8;color:#17131f;border:2px solid #2a1838;border-radius:12px;padding:16px;font:15px/1.5 system-ui,-apple-system,'Segoe UI',sans-serif;box-shadow:0 14px 34px rgba(23,19,31,.3);text-align:left}h2{font:700 17px/1.3 system-ui,sans-serif;margin:0 0 8px;color:#17131f}h3{font:700 15px/1.3 system-ui,sans-serif;margin:14px 0 6px;color:#17131f}p{margin:6px 0}label{display:flex;gap:8px;align-items:flex-start;margin:10px 0;cursor:pointer}input{margin-top:4px;width:18px;height:18px;flex:none}button,a.b{font:700 14px/1.2 system-ui,sans-serif;padding:9px 12px;border-radius:8px;border:2px solid #2a1838;background:#2a1838;color:#fff;cursor:pointer;text-decoration:none;display:inline-block;margin:4px 6px 0 0}button.s{background:#fff;color:#2a1838}button:disabled{background:#e9e4ee;color:#4d4555;border-color:#8a8193;cursor:not-allowed}ul{margin:4px 0;padding-left:20px}li{margin:6px 0}dl{margin:8px 0;display:grid;grid-template-columns:auto 1fr;gap:4px 10px}dt{color:#4d4555}dd{margin:0;font-weight:700}.g{font:700 12px/1 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.04em;padding:3px 6px;border-radius:4px;margin-right:6px;display:inline-block}.alta{background:#a3271a;color:#fff}.media{background:#7a4b00;color:#fff}.baja{background:#30507a;color:#fff}.n{color:#4d4555;font-size:13px}.ok{color:#1d6b4a;font-weight:700}.aviso{background:#fff1d6;border-left:4px solid #7a4b00;padding:6px 10px;border-radius:4px}details{margin:2px 0}summary{cursor:pointer;color:#5b2f86;font-weight:700}code{font:13px ui-monospace,Consolas,monospace}:focus-visible{outline:3px solid #6a3d91;outline-offset:2px}";
// Motor del escáner gratuito de consentimiento (1 página). Misma lógica que correccion/motor.py (comparada en tests/).
// Lógica pura: recibe lo que ve el navegador del dueño del sitio y devuelve hallazgos. No envía nada a ningún servidor.
var N15Motor = (function () {
  var V2 = ["ad_storage", "analytics_storage", "ad_user_data", "ad_personalization"];
  var ORDEN = { alta: 0, media: 1, baja: 2 };

  function partes(url) {
    try { var u = new URL(url); return [(u.hostname || "").toLowerCase(), u.pathname || "/"]; } catch (e) { return ["", "/"]; }
  }
  function coincide(url, patron) {
    var p = partes(url), host = p[0], ruta = p[1];
    var i = patron.indexOf("/"), dom = i < 0 ? patron : patron.slice(0, i), pre = i < 0 ? "" : patron.slice(i + 1);
    if (!host || !(host === dom || host.slice(-(dom.length + 1)) === "." + dom)) return false;
    return !pre || ruta.replace(/^\/+/, "").indexOf(pre) === 0;
  }
  function glob(nombre, patron) {
    var re = patron.split("*").map(function (s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join(".*");
    return new RegExp("^(?:" + re + ")$").test(nombre);
  }
  function esTercero(url, sitio) {
    var h = partes(url)[0], s = partes(sitio)[0];
    var raiz = s.split(".").slice(-2).join(".");
    return !!h && !(h === s || h.slice(-(raiz.length + 1)) === "." + raiz || h === raiz);
  }
  function proveedorDeUrl(url, f) {
    for (var i = 0; i < f.proveedores.length; i++) {
      var p = f.proveedores[i];
      if (p.dominios.some(function (d) { return coincide(url, d); })) return p;
    }
    return null;
  }
  function proveedorDeCookie(nombre, f) {
    for (var i = 0; i < f.proveedores.length; i++) {
      var p = f.proveedores[i];
      if (p.cookies.some(function (c) { return glob(nombre, c); })) return p;
    }
    return null;
  }
  function cmpDe(captura, f) {
    var urls = (captura.recursos || []).concat(captura.etiquetas || []);
    for (var i = 0; i < urls.length; i++) {
      for (var j = 0; j < f.cmp.length; j++) {
        if (f.cmp[j].dominios.some(function (d) { return coincide(urls[i], d); })) return f.cmp[j].nombre;
      }
    }
    return captura.cmp_dom === undefined ? null : captura.cmp_dom;
  }
  function proveedores(captura, f) {
    var out = {}, sitio = captura.url || "";
    function entrada(p) {
      if (!out[p.id]) out[p.id] = { nombre: p.nombre, categoria: p.categoria, recursos: 0, etiquetas: 0, cookies: [] };
      return out[p.id];
    }
    ["recursos", "etiquetas"].forEach(function (campo) {
      var vistos = {};
      (captura[campo] || []).forEach(function (u) {
        if (vistos[u] || !esTercero(u, sitio)) return;
        vistos[u] = true;
        var p = proveedorDeUrl(u, f);
        if (p) entrada(p)[campo] += 1;
      });
    });
    (captura.cookies || []).forEach(function (c) {
      var p = proveedorDeCookie(c, f);
      if (p && entrada(p).cookies.indexOf(c) < 0) out[p.id].cookies.push(c);
    });
    Object.keys(out).forEach(function (k) { out[k].cookies.sort(); });
    return out;
  }
  function consentMode(captura) {
    function ultimo(accion) {
      var vals = (captura.consent || []).filter(function (e) { return e.accion === accion; }).map(function (e) { return e.valores || {}; });
      return vals.length ? vals[vals.length - 1] : null;
    }
    var d = ultimo("default"), u = ultimo("update");
    return {
      "default": d, update: u,
      faltan_v2: V2.filter(function (k) { return d !== null && !Object.prototype.hasOwnProperty.call(d, k); }),
      default_concedido: V2.filter(function (k) { return d !== null && d[k] === "granted"; })
    };
  }
  function pct(x) { return Math.floor(x * 100 + 0.5); }
  function botonesIguales(b) {
    var a = b.aceptar, r = b.rechazar;
    var area = Math.min(a.area, r.area) / Math.max(a.area, r.area, 1);
    var fuente = Math.min(a.fuente, r.fuente) / Math.max(a.fuente, r.fuente, 1);
    var relleno = function (x) { return !/^(?:rgba\(0, 0, 0, 0\)|transparent)/.test(x.fondo || ""); };
    var mismo = relleno(a) === relleno(r);
    return { iguales: area >= 0.6 && fuente >= 0.85 && mismo, area_pct: pct(area), fuente_pct: pct(fuente), mismo_estilo: mismo };
  }
  function ordenados(o) { return Object.keys(o).sort(); }

  function analizar(captura, f, rechazo) {
    rechazo = rechazo || null;
    var prov = proveedores(captura, f), cm = consentMode(captura), yaEligio = cm.update !== null;
    var b = captura.botones || {}, out = [];
    function add(id, gravedad, evidencia) { out.push({ id: id, gravedad: gravedad, evidencia: evidencia }); }
    var publicidad = ordenados(prov).filter(function (k) { return prov[k].categoria === "publicidad"; });
    var provR = rechazo ? proveedores(rechazo, f) : {};
    var hayPublicidad = publicidad.length > 0 || ordenados(provR).some(function (k) { return provR[k].categoria === "publicidad"; });
    var hayProv = ordenados(prov).length > 0;
    if (hayProv && !yaEligio) {
      var ev = {};
      ordenados(prov).forEach(function (k) { ev[k] = { recursos: prov[k].recursos, etiquetas: prov[k].etiquetas, cookies: prov[k].cookies }; });
      add("antes", "alta", ev);
    }
    if (!yaEligio) {
      if (!b.aceptar && !b.rechazar) {
        if (hayProv) add("sin_banner", "alta", { botones_visibles: [] });
      } else if (!b.rechazar) {
        add("capa", "alta", { botones_visibles: Object.keys(b).map(function (k) { return b[k]; }).filter(Boolean).map(function (v) { return v.texto; }).sort() });
      } else if (b.aceptar) {
        var ig = botonesIguales(b);
        if (!ig.iguales) add("desigual", "media", { area_pct: ig.area_pct, fuente_pct: ig.fuente_pct, mismo_estilo: ig.mismo_estilo });
      }
    }
    if (prov.google_analytics || prov.google_ads || cm["default"] !== null) {
      if (cm["default"] === null) add("cm_falta", "media", { dataLayer: "sin gtag('consent','default')" });
      else {
        if (cm.faltan_v2.length) add("cm_v2", "media", { faltan: cm.faltan_v2 });
        if (cm.default_concedido.length) add("cm_concedido", "alta", { concedidas_por_defecto: cm.default_concedido });
      }
    }
    if (rechazo !== null && ordenados(provR).length) add("rechazo", "alta", { proveedores: ordenados(provR) });
    var gpc = {};
    if (captura.gpc) publicidad.forEach(function (k) { gpc[k] = true; });
    ordenados(provR).forEach(function (k) { if (provR[k].categoria === "publicidad" && rechazo.gpc) gpc[k] = true; });
    if (ordenados(gpc).length) add("gpc", "alta", { publicidad_con_gpc: ordenados(gpc) });
    if (hayPublicidad && !captura.no_vender) add("no_vender", "baja", { texto_buscado: "Do Not Sell / No vender / Your Privacy Choices" });
    out.sort(function (x, y) { return ORDEN[x.gravedad] - ORDEN[y.gravedad]; });
    var cuenta = function (g) { return out.filter(function (h) { return h.gravedad === g; }).length; };
    return {
      proveedores: prov, marketing: ordenados(prov), publicidad: publicidad, consent_mode: cm, cmp: cmpDe(captura, f),
      ya_eligio: yaEligio, con_rechazo: rechazo !== null, hallazgos: out,
      resumen: { alta: cuenta("alta"), media: cuenta("media"), baja: cuenta("baja") }
    };
  }
  return { analizar: analizar, proveedores: proveedores, consentMode: consentMode, esTercero: esTercero, botonesIguales: botonesIguales };
})();


// Escáner gratuito de consentimiento (1 página) para usar en SU PROPIO sitio, con el marcador de la página.
// Corre en su navegador, sobre la página que tiene abierta: mira qué trackers ya cargaron, las cookies, el Consent Mode
// del dataLayer, los botones del banner, el enlace «No vender» y la señal GPC. No pulsa nada y no envía nada a ningún servidor.
// Antes de revisar pide confirmar que es el dueño del sitio o tiene autorización.
// build_site.py lo une con N15_FIRMAS, N15_TEXTOS y motor.js en site/escaner.js.
var N15_UI = (function () {
  var yo = document.currentScript && document.currentScript.src ? new URL(document.currentScript.src) : null;
  var BASE = yo ? yo.origin : "https://n15-correccion-consentimiento.vercel.app";
  var pedido = yo ? yo.searchParams.get("lang") : null;
  var lang = pedido === "es" || pedido === "en" ? pedido : (/^es\b/i.test(navigator.language || "") ? "es" : "en");
  var ES = lang === "es";
  var CLAVE = "n15-captura-antes";
  var T = ES ? {
    t: "Revisión gratuita de consentimiento (1 página)",
    intro: "Úselo en una página de SU sitio, en una ventana privada y sin tocar el banner de cookies. Solo mira lo que su navegador ya cargó: no pulsa nada ni envía nada.",
    c: "Confirmo que soy el dueño de este sitio o tengo autorización para revisarlo.",
    go: "Revisar esta página", go2: "Comprobar después de rechazar", x: "Cerrar", otra: "Empezar de nuevo",
    hay_antes: "Ya revisó esta página antes de elegir. Si ya pulsó «Rechazar» y recargó, compruebe ahora el rechazo.",
    res: "Resultado", sin: "No se detectaron problemas en esta página.", trackers: "Trackers de marketing vistos",
    ninguno: "ninguno", cm: "Consent Mode", cm_no: "sin gtag('consent','default')", cmp: "Gestor de consentimiento", cmp_no: "no reconocido",
    gpc: "Señal GPC de su navegador", si: "activada", no: "desactivada", arreglo: "Cómo se arregla",
    alta: "alta", media: "media", baja: "baja", hallazgos: "Hallazgos",
    ya: "Aviso: esta página ya registró una elección de consentimiento. Para ver lo que pasa antes de elegir, ábrala en una ventana privada.",
    paso2: "Para comprobar el rechazo: pulse «Rechazar» en su banner, recargue la página y vuelva a pulsar el marcador.",
    cta: "Calcular el precio de la corrección", copiar: "Copiar resumen", copiado: "Resumen copiado.",
    nota: "Revisión automática y parcial de una sola página. No ve el etiquetado del lado del servidor, las cookies HttpOnly ni lo que cargue dentro de iframes. No es asesoría legal.",
    fuentes: "{r} peticiones vistas · {e} etiquetas · cookies: {c}"
  } : {
    t: "Free consent check (1 page)",
    intro: "Use it on a page of YOUR site, in a private window, without touching the cookie banner. It only reads what your browser already loaded: it clicks nothing and sends nothing.",
    c: "I confirm I own this site or am authorized to check it.",
    go: "Check this page", go2: "Check after rejecting", x: "Close", otra: "Start over",
    hay_antes: "You already checked this page before choosing. If you have clicked “Reject” and reloaded, check the rejection now.",
    res: "Result", sin: "No problems detected on this page.", trackers: "Marketing trackers seen",
    ninguno: "none", cm: "Consent Mode", cm_no: "no gtag('consent','default')", cmp: "Consent manager", cmp_no: "not recognized",
    gpc: "Your browser’s GPC signal", si: "on", no: "off", arreglo: "How to fix it",
    alta: "high", media: "medium", baja: "low", hallazgos: "Findings",
    ya: "Note: this page already stored a consent choice. To see what happens before choosing, open it in a private window.",
    paso2: "To check rejection: click “Reject” in your banner, reload the page and click the bookmark again.",
    cta: "Price the fix", copiar: "Copy summary", copiado: "Summary copied.",
    nota: "Automated, partial check of a single page. It can't see server-side tagging, HttpOnly cookies or what loads inside iframes. Not legal advice.",
    fuentes: "{r} requests seen · {e} tags · cookies: {c}"
  };
  var CSS = N15_CSS;

  function el(tag, attrs, hijos) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === "texto") e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (hijos || []).forEach(function (h) { if (h) e.appendChild(typeof h === "string" ? document.createTextNode(h) : h); });
    return e;
  }

  var JS_BOTONES = function (reTxt) {
    var re = { aceptar: new RegExp(reTxt.aceptar, "i"), rechazar: new RegExp(reTxt.rechazar, "i"), config: new RegExp(reTxt.config, "i") };
    var vis = function (e) {
      var r = e.getBoundingClientRect(), s = getComputedStyle(e);
      return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && e.offsetParent !== null;
    };
    var out = {};
    Array.prototype.forEach.call(document.querySelectorAll("button, a, [role=button], input[type=button], input[type=submit]"), function (e) {
      if (!vis(e)) return;
      var t = (e.innerText || e.value || e.getAttribute("aria-label") || "").trim();
      if (!t || t.length > 60) return;
      var ks = ["rechazar", "aceptar", "config"];
      for (var i = 0; i < ks.length; i++) {
        var k = ks[i];
        if (!out[k] && re[k].test(t)) {
          var r = e.getBoundingClientRect(), s = getComputedStyle(e);
          out[k] = { texto: t, area: Math.round(r.width * r.height), fuente: parseFloat(s.fontSize), fondo: s.backgroundColor };
          break;
        }
      }
    });
    return out;
  };

  function capturar() {
    var etiquetas = Array.prototype.map.call(document.querySelectorAll("script[src], iframe[src], img[src]"), function (e) { return e.src; }).slice(0, 800);
    var recursos = (performance.getEntriesByType ? performance.getEntriesByType("resource") : []).map(function (e) { return e.name; }).slice(0, 1500);
    var cookies = document.cookie.split(";").map(function (c) { return c.split("=")[0].trim(); }).filter(Boolean);
    var consent = (window.dataLayer || []).filter(function (e) { return e && e[0] === "consent"; })
      .map(function (e) { return { accion: e[1], valores: Object.assign({}, e[2]) }; });
    var cmpDom = null;
    N15_FIRMAS.cmp.forEach(function (c) { try { if (!cmpDom && document.querySelector(c.aceptar)) cmpDom = c.nombre; } catch (err) { /* selector no válido */ } });
    var texto = document.body ? document.body.innerText : "";
    return {
      url: location.href.split("#")[0], recursos: recursos, etiquetas: etiquetas, cookies: cookies, consent: consent,
      gpc: navigator.globalPrivacyControl === true, botones: JS_BOTONES(N15_FIRMAS.texto),
      no_vender: new RegExp(N15_FIRMAS.texto.no_vender, "i").test(texto), cmp_dom: cmpDom, fecha: new Date().toISOString()
    };
  }

  function guardado() {
    try {
      var g = JSON.parse(sessionStorage.getItem(CLAVE) || "null");
      return g && g.url && g.url.split("?")[0] === location.href.split("#")[0].split("?")[0] ? g : null;
    } catch (e) { return null; }
  }

  function resumenTexto(r) {
    var l = [T.t + " · " + location.hostname, T.trackers + ": " + (r.marketing.map(function (k) { return r.proveedores[k].nombre; }).join(", ") || T.ninguno)];
    r.hallazgos.forEach(function (h) { l.push("[" + T[h.gravedad] + "] " + N15_TEXTOS.hallazgos[h.id].titulo[lang]); });
    return l.join("\n");
  }

  function pintar(out, r) {
    out.textContent = "";
    out.appendChild(el("h3", { texto: T.res }));
    if (r.ya_eligio && !r.con_rechazo) out.appendChild(el("p", { "class": "aviso", texto: T.ya }));
    var lista = r.marketing.map(function (k) { return r.proveedores[k].nombre; }).join(", ") || T.ninguno;
    var cm = r.consent_mode["default"];
    var cmTxt = cm === null ? T.cm_no : Object.keys(cm).filter(function (k) { return /_storage$|^ad_/.test(k); }).map(function (k) { return k + "=" + cm[k]; }).join(", ");
    out.appendChild(el("dl", {}, [
      el("dt", { texto: T.trackers }), el("dd", { texto: lista }),
      el("dt", { texto: T.cm }), el("dd", {}, [el("code", { texto: cmTxt })]),
      el("dt", { texto: T.cmp }), el("dd", { texto: r.cmp || T.cmp_no }),
      el("dt", { texto: T.gpc }), el("dd", { texto: capturaActual.gpc ? T.si : T.no })
    ]));
    if (!r.hallazgos.length) {
      out.appendChild(el("p", { "class": "ok", texto: T.sin }));
    } else {
      out.appendChild(el("h3", { texto: T.hallazgos + ": " + r.hallazgos.length }));
      out.appendChild(el("ul", { "class": "h" }, r.hallazgos.map(function (h) {
        var tx = N15_TEXTOS.hallazgos[h.id];
        return el("li", { "data-id": h.id }, [el("span", { "class": "g " + h.gravedad, texto: T[h.gravedad] }), tx.titulo[lang],
          el("details", {}, [el("summary", { texto: T.arreglo }), el("p", { texto: tx.arreglo[lang] })])]);
      })));
    }
    r.marketing.forEach(function (k) {
      var p = r.proveedores[k];
      out.appendChild(el("p", { "class": "n", texto: p.nombre + ": " + T.fuentes.replace("{r}", p.recursos).replace("{e}", p.etiquetas).replace("{c}", p.cookies.join(", ") || "—") }));
    });
    if (!r.con_rechazo) out.appendChild(el("p", { texto: T.paso2 }));
    var cp = el("button", { type: "button", "class": "s", texto: T.copiar });
    var st = el("p", { "class": "n", role: "status" });
    cp.addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText(resumenTexto(r)).then(function () { st.textContent = T.copiado; }, function () {});
    });
    out.appendChild(el("p", {}, [el("a", { "class": "b", href: BASE + (ES ? "/es/" : "/") + "#cotizar", target: "_blank", rel: "noopener", texto: T.cta }), cp]));
    out.appendChild(st);
  }

  var capturaActual = null;
  function abrir() {
    var viejo = document.getElementById("n15-escaner");
    if (viejo) viejo.remove();
    var host = el("div", { id: "n15-escaner" });
    var root = host.attachShadow ? host.attachShadow({ mode: "open" }) : host;
    try {
      var hoja = new CSSStyleSheet();
      hoja.replaceSync(CSS);
      root.adoptedStyleSheets = [hoja];
    } catch (e) {
      root.appendChild(el("link", { rel: "stylesheet", href: BASE + "/escaner.css" }));
    }
    var previo = guardado();
    var ok = el("input", { type: "checkbox", id: "ok" });
    var go = el("button", { type: "button", id: "go", disabled: "" , texto: T.go });
    var go2 = previo ? el("button", { type: "button", id: "go2", disabled: "", texto: T.go2 }) : null;
    var x = el("button", { type: "button", "class": "s", id: "x", texto: T.x });
    var out = el("div", { id: "out", "aria-live": "polite" });
    var panel = el("aside", { "class": "p", lang: lang, "aria-labelledby": "n15-t" }, [
      el("h2", { id: "n15-t", texto: T.t }), el("p", { texto: T.intro }),
      previo ? el("p", { "class": "aviso", texto: T.hay_antes }) : null,
      el("label", {}, [ok, el("span", { texto: T.c })]),
      el("div", {}, [go2, go, x]), out, el("p", { "class": "n", texto: T.nota })
    ]);
    root.appendChild(panel);
    document.body.appendChild(host);
    ok.addEventListener("change", function () { go.disabled = !ok.checked; if (go2) go2.disabled = !ok.checked; });
    x.addEventListener("click", function () { host.remove(); });
    go.addEventListener("click", function () {
      capturaActual = capturar();
      try { sessionStorage.setItem(CLAVE, JSON.stringify(capturaActual)); } catch (e) { /* sin almacenamiento */ }
      var r = N15Motor.analizar(capturaActual, N15_FIRMAS, null);
      window.N15Escaner = { captura: capturaActual, rechazo: null, resultado: r };
      pintar(out, r);
    });
    if (go2) go2.addEventListener("click", function () {
      var rech = capturar();
      capturaActual = previo;
      var r = N15Motor.analizar(previo, N15_FIRMAS, rech);
      window.N15Escaner = { captura: previo, rechazo: rech, resultado: r };
      try { sessionStorage.removeItem(CLAVE); } catch (e) { /* sin almacenamiento */ }
      pintar(out, r);
    });
    ok.focus();
  }
  return { abrir: abrir, capturar: capturar };
})();
N15_UI.abrir();

})();