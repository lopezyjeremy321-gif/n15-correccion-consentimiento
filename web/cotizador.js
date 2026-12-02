// Cotizador de la corrección: elige el plan y calcula el precio en el navegador. Misma lógica que correccion/cotizador.py.
// El botón abre un correo con las respuestas; no se envía nada a ningún servidor.
"use strict";
var N15Cotizador = {
  entero: function (x, lo, hi, defecto) {
    var vacio = x === null || x === undefined || (typeof x === "string" && x.trim() === "");
    var n = vacio ? NaN : Number(x);
    n = isFinite(n) ? Math.trunc(n) : defecto;
    return Math.max(lo, Math.min(hi, n));
  },
  cotizar: function (c, dominios, idiomas, etiquetas, consentMode, combo, monitoreo) {
    var d = this.entero(dominios, 1, 20, 1), i = this.entero(idiomas, 1, 10, 1), e = this.entero(etiquetas, 0, 30, 1);
    var mon = Object.prototype.hasOwnProperty.call(c.MONITOREO, monitoreo) ? c.MONITOREO[monitoreo] : 0;
    if (d > c.MAX.dominios || i > c.MAX.idiomas) return { plan: "a_medida", precio: null, descuento: 0, total: null, dias: null, monitoreo_mes: mon };
    var plan = d > 1 || i > 1 ? "multi" : consentMode || e > 2 ? "completa" : "esencial";
    var precio = c.PLANES[plan].precio;
    var desc = combo ? Math.floor(precio * c.COMBO + 0.5) : 0;
    return { plan: plan, precio: precio, descuento: desc, total: precio - desc, dias: c.PLANES[plan].dias, monitoreo_mes: mon };
  }
};
if (typeof module !== "undefined") module.exports = N15Cotizador;

if (typeof document !== "undefined") {
  (function () {
    var f = document.getElementById("cotizador");
    if (!f) return;
    var c = JSON.parse(document.getElementById("datos-cotizador").textContent);
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    var fmt = function (x) { return "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" }); };
    var leer = function () {
      var d = new FormData(f);
      return N15Cotizador.cotizar(c, d.get("dominios"), d.get("idiomas"), d.get("etiquetas"), d.get("consent_mode") === "si", d.get("combo") === "si", d.get("monitoreo"));
    };
    var poner = function (id, txt) { document.getElementById(id).textContent = txt; };
    var pintar = function () {
      var r = leer();
      if (r.plan === "a_medida") {
        poner("q-plan", c.textos.a_medida); poner("q-precio", c.textos.consultar); poner("q-descuento", "—"); poner("q-total", c.textos.consultar); poner("q-dias", "—");
      } else {
        poner("q-plan", c.PLANES[r.plan].nombre[lang]);
        poner("q-precio", fmt(r.precio));
        poner("q-descuento", r.descuento ? "−" + fmt(r.descuento) : "—");
        poner("q-total", fmt(r.total));
        poner("q-dias", c.textos.dias.replace("{d}", r.dias));
      }
      poner("q-monitoreo", r.monitoreo_mes ? c.textos.mes.replace("{p}", fmt(r.monitoreo_mes)) : c.textos.sin_monitoreo);
      return r;
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var r = pintar();
      var lineas = Array.prototype.map.call(f.querySelectorAll("[data-etiqueta]"), function (el) {
        return el.getAttribute("data-etiqueta") + ": " + (el.tagName === "SELECT" ? el.selectedOptions[0].textContent : (el.value || "—"));
      });
      lineas.push(document.getElementById("q-plan").textContent + " · " + document.getElementById("q-total").textContent);
      var asunto = encodeURIComponent(c.textos.asunto);
      window.location.href = "mailto:jeremy@jeiperdservices.com?subject=" + asunto + "&body=" + encodeURIComponent(lineas.join("\n"));
      return r;
    });
  })();
}
