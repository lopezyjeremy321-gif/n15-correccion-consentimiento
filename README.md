# N15 · Corrección de cookies y Consent Mode v2 (revisión gratis como gancho)

Negocio: una **revisión gratuita de una página** que el dueño ejecuta en su propio sitio (marcador en su navegador) muestra si Meta, Google o TikTok se cargan antes de elegir; lo que se cobra es la **corrección** (Google Tag Manager + Consent Mode v2 + CMP bien configurado), US$600–1.500 a precio fijo. Nadie paga otra suscripción: el monitoreo es opcional.

Página: https://n15-correccion-consentimiento.vercel.app/es/ · Inglés: https://n15-correccion-consentimiento.vercel.app/ · [English README](README.en.md)
Prueba técnica: [PP10 · verificador de consentimiento](https://pp10-verificador-consentimiento.vercel.app/es/) (su motor, sus escaneos reales y su tienda demo se reutilizan aquí).

> «Moda Guayacán (demo)» es una tienda inventada con identificadores falsos. **No es asesoría legal ni de DPO.** Precios = inferencia, pendientes de aprobación.

![Página](docs/capturas/pagina-claro.png)

## Resultados medidos (`verificacion/resultados.json`)
La revisión gratuita usada de verdad en el navegador, con las mismas cabeceras (CSP) que Vercel:

| Corrida | Hallazgos |
|---|---|
| Tienda con fallos, sin tocar el banner | 5: trackers antes de elegir (Google Analytics, Meta, TikTok), sin «Rechazar» en la primera capa, Consent Mode concedido por defecto, faltan señales v2, sin «No vender» |
| Tienda con fallos, tras «Rechazar» y recargar | 6 (+ «después de rechazar siguen los trackers») |
| Tienda con fallos, con GPC | 6 (+ «se ignora la señal GPC») |
| Tienda corregida: sin tocar, tras rechazar y con GPC | **0** |

- Resultado del navegador **idéntico** al de `correccion/motor.py` en las 6 corridas; motor JS = Python también en 10 casos de prueba con node.
- Cotizador usado en la página = Python (1 dominio, 2 idiomas, cliente de N2/N4: US$1.350).
- 0 respuestas de terceros: las 3 peticiones de la tienda rota (Google, Meta, TikTok) las bloqueó la CSP.
- axe (WCAG 2.2 AA + buenas prácticas): **0 violaciones** en 14 páginas×modo (EN, ES, términos, privacidad y la tienda corregida con el panel abierto, claro y oscuro). Móvil 390 px sin scroll horizontal. 14 pruebas OK. **Criterios: 16/16.**
- Monitor (demo sin red con los escaneos reales de PP10): rota→corregida = 7 hallazgos resueltos; corregida→rota = 6 alertas de tracker nuevo antes del consentimiento.

![Escáner en la tienda con fallos](docs/capturas/escaner-tienda-mala.png)

## Qué hay
- `web/motor.js` ↔ `correccion/motor.py`: reglas de PP10 para una captura del navegador. `web/escaner-ui.js`: panel en Shadow DOM con casilla de autorización.
- `web/cotizador.js` ↔ `correccion/cotizador.py`: planes Esencial/Completa/Varios dominios, monitoreo y descuento por paquete con N2/N4.
- `correccion/monitor.py`: token de propiedad por dominio, historial y alertas; `consent_check/`: motor de PP10 (sin modo prospección).
- `docs/cmp/`: guías Cookiebot, OneTrust, CookieYes y Complianz (ES/EN). `negocio/`: términos, privacidad, SOW, Creem, prospección (borradores).

Comandos: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md) · Pendientes: [PENDIENTES.md](PENDIENTES.md)

## Límites
La revisión gratuita ve una página en un momento: no ve sGTM, cookies HttpOnly ni iframes. Nunca se escanean sitios de terceros desde un servidor.

## Licencia
Código MIT. Fuentes Gabarito, Commissioner y Spline Sans Mono bajo SIL Open Font License 1.1.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
