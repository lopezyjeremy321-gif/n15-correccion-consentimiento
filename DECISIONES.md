# Decisiones · N15

1. **Ajuste de la lista auditada aplicado.** El prompt N15 pedía un «escaneo recurrente» por suscripción; la lista auditada (`LISTA-40-AUDITADA.md`, fila N15) lo cambia a «Corrección de cookies y Consent Mode v2 (escáner gratis como gancho)», US$600–1.500. Se vende la corrección; el monitoreo queda opcional y secundario.
2. **El gancho gratuito corre en el navegador del dueño, no en un servidor.** Como el escáner de N2: un marcador que carga `escaner.js` en la página que el visitante tiene abierta y pide confirmar que es el dueño o tiene autorización. No pulsa nada y no envía nada. Para comprobar el rechazo, el propio visitante pulsa «Rechazar», recarga y vuelve a pulsar el marcador (la primera captura se guarda en el sessionStorage de su sitio).
3. **Qué puede ver el marcador:** recursos cargados (Resource Timing), etiquetas `<script>/<iframe>/<img>` de terceros, cookies no HttpOnly, entradas de Consent Mode del `dataLayer`, botones del banner, enlace «No vender» y la señal GPC. No ve sGTM, cookies HttpOnly ni iframes. Se dice en la página y en el panel.
4. **Reutilización de PP10 sin tocar su repo:** se copiaron `consent_check/` (motor, firmas de 20 proveedores y 8 CMP), sus dos escaneos reales (`datos/pp10/`), los PDF de ejemplo y la tienda demo. Cambios en la copia: `__main__.py` sin «prospectar» y con verificación de propiedad; la tienda tiene el botón «Probar el escáner gratuito aquí» y usa las fuentes de N15.
5. **Motor del navegador = reglas de PP10 para una sola captura**, en JS y en Python (`web/motor.js`, `correccion/motor.py`), comparados con node en 10 casos y en el navegador en 7 corridas. Diferencias con PP10: «antes» se suprime si la página ya registró una elección (aviso de usar ventana privada); se añade `sin_banner`; «No vender» solo se marca si hay publicidad.
6. **En la copia publicada la CSP bloquea Google, Meta y TikTok** en la tienda rota; el marcador los detecta igual por las etiquetas que siguen en la página. La verificación local usa las mismas cabeceras que Vercel: 0 respuestas de terceros; las 3 peticiones las bloqueó el navegador (motivo «csp»).
7. **Cabecera «la línea del clic»** con datos reales: peticiones y cookies por proveedor antes y después del clic en el escenario «aceptar» de PP10.
8. **Monitoreo opcional** sobre el motor de PP10: token HMAC por dominio (meta o `/.well-known/n15-verificacion.txt`), historial con fecha y alertas de tracker nuevo antes del consentimiento. Demo sin red con los escaneos de PP10: rota→corregida = 7 hallazgos resueltos; corregida→rota = 6 alertas de tracker nuevo. El workflow semanal es un borrador en `docs/ci/`.
9. **Precios [inferencia], Jeremy debe aprobarlos:** Esencial US$600 (1 sitio, 1 CMP, ≤2 etiquetas, 3 días), Completa US$1.000 (Consent Mode v2 o >2 etiquetas, 5 días), Varios dominios o idiomas US$1.500 (≤3, 8 días), más de 3 = a medida; monitoreo US$49/99 al mes; 10 % de descuento a clientes de N2 o N4; pago 50/50. Plazos también [inferencia].
10. **Guías por CMP** (Cookiebot, OneTrust, CookieYes, Complianz) en ES y EN: dicen qué buscar, no la ruta exacta del menú, porque cambia con las versiones.
11. **Fuentes:** Gabarito (títulos), Commissioner (texto) y Spline Sans Mono (datos), de Fontsource vía jsDelivr, OFL-1.1 (versión 5.3.0), no usadas en los otros repos.
12. **Términos y privacidad** propios, en borrador, con límite de responsabilidad (lo pagado en 12 meses) y «no es asesoría legal ni de DPO».

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los productos «50% deposit» se cobran dos veces: al firmar y al entregar (el mismo enlace sirve para ambos pagos).
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Consent fix · Essential · 50% deposit | US$300 | https://www.creem.io/payment/prod_5vmgvkG1uVnokIgQPyWZUJ |
| Consent fix · Complete · 50% deposit | US$500 | https://www.creem.io/payment/prod_4tl0RRRDUK08RVDIWT4oQv |
| Consent fix · multi-domain or multi-language · 50% deposit | US$750 | https://www.creem.io/payment/prod_6jonzsbt1t1wSYtU3VtzTh |
| Consent monitoring · Basic | US$49/mes | https://www.creem.io/payment/prod_7iR2i0Y0YX4rSQvvefefAq |
| Consent monitoring · Plus | US$99/mes | https://www.creem.io/payment/prod_2QU7hZT4VGMseMd3SSsv6X |


## 2026-12-04 · Página de monitoreo de consentimiento

- Nueva página `/consent-monitoring/` (`/es/monitoreo-consentimiento/`) con los planes y enlaces de Creem de `negocio/creem-links.json`; 50 preguntas frecuentes por idioma.
- Un solo botón principal por página (compras, tienda de demostración y cotizador en `cta sec`). Fondos crema y bordes laterales de color quitados; H1 con el servicio.
