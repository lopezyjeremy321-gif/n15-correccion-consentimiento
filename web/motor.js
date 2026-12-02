// Motor del escáner gratuito de consentimiento (1 página). Misma lógica que correccion/motor.py (comparada en tests/).
// Lógica pura: recibe lo que ve el navegador del dueño del sitio y devuelve hallazgos. No envía nada a ningún servidor.
"use strict";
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
if (typeof module !== "undefined") module.exports = N15Motor;
