// Botón del aviso de demo: carga el escáner gratuito en esta tienda, igual que el marcador en el sitio del dueño.
"use strict";
(function () {
  var b = document.getElementById("n15-lanzar");
  if (!b) return;
  var lang = new URLSearchParams(location.search).get("lang") === "en" ? "en" : "es";
  b.addEventListener("click", function () {
    var s = document.createElement("script");
    s.src = "/escaner.js?lang=" + lang + "&t=" + Date.now();
    document.body.appendChild(s);
  });
})();
