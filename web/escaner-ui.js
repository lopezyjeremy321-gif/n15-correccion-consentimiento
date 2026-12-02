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
