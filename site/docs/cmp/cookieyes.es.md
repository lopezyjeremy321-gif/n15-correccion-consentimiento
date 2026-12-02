# Guía de corrección · CookieYes

Pasos para que CookieYes, Google Tag Manager y Consent Mode v2 trabajen juntos. Guía técnica, no asesoría legal: lo que debe decir su política de privacidad lo decide su abogado o DPO.

## Antes de tocar nada

- Haga la revisión gratuita (marcador) en una ventana privada y guarde el resultado: es su «antes».
- Haga una lista de todas las etiquetas: las de GTM, las pegadas en el tema y las que añaden plugins o apps.

## 1. Instalación

- Instalación recomendada: la plantilla de CookieYes en la galería de plantillas de la comunidad de GTM, o el script del sitio una sola vez en el <head>.

## 2. Consent Mode v2 por defecto

- Las cuatro señales en «denied» antes de cualquier etiqueta de Google: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Solo el clic del visitante las cambia a «granted» (con `gtag('consent','update', …)` que envía el CMP).

## 3. Etiquetas que no son de Google

- Meta, TikTok, LinkedIn, Pinterest y similares no leen Consent Mode: en GTM, exija el consentimiento de marketing (consentimiento adicional `ad_storage` o el evento de consentimiento del CMP como activador).
- Quite cualquier copia de esos píxeles fuera de GTM.

## 4. Banner

- En la personalización del banner, muestre «Rechazar todo» en la primera capa con el mismo tamaño y estilo que «Aceptar todo».

## 5. Comprobar

- Vista previa de GTM (Tag Assistant): pestaña de consentimiento con todo «denied» al cargar y ninguna etiqueta de marketing disparada.
- Vuelva a pasar el marcador en una ventana privada sin tocar el banner: 0 trackers de marketing.
- Pulse «Rechazar», recargue y pase el marcador con «Comprobar después de rechazar»: 0 trackers.
- Con su autorización, ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) y le entrego el informe antes/después.

## Notas de CookieYes

- En la configuración avanzada de CookieYes, active la compatibilidad con Google Consent Mode (GCM) y compruebe que los valores por defecto quedan en «denied» para las regiones con consentimiento previo.
- Si vende a California, active la opción de respetar la señal GPC si su plan la incluye, y el enlace «Do Not Sell or Share».

¿Prefiere que lo haga yo? Precio fijo desde US$600 [inferencia]: https://n15-correccion-consentimiento.vercel.app/es/#cotizar
