# Guía de corrección · Cookiebot (Usercentrics)

Pasos para que Cookiebot (Usercentrics), Google Tag Manager y Consent Mode v2 trabajen juntos. Guía técnica, no asesoría legal: lo que debe decir su política de privacidad lo decide su abogado o DPO.

## Antes de tocar nada

- Haga la revisión gratuita (marcador) en una ventana privada y guarde el resultado: es su «antes».
- Haga una lista de todas las etiquetas: las de GTM, las pegadas en el tema y las que añaden plugins o apps.

## 1. Instalación

- Instalación recomendada: la plantilla oficial de Cookiebot en la galería de plantillas de la comunidad de Google Tag Manager, disparada con «Consent Initialization – All Pages». Si el script está pegado en el tema, quítelo para no cargarlo dos veces.

## 2. Consent Mode v2 por defecto

- Las cuatro señales en «denied» antes de cualquier etiqueta de Google: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Solo el clic del visitante las cambia a «granted» (con `gtag('consent','update', …)` que envía el CMP).

## 3. Etiquetas que no son de Google

- Meta, TikTok, LinkedIn, Pinterest y similares no leen Consent Mode: en GTM, exija el consentimiento de marketing (consentimiento adicional `ad_storage` o el evento de consentimiento del CMP como activador).
- Quite cualquier copia de esos píxeles fuera de GTM.

## 4. Banner

- En la configuración del banner, active el botón de rechazo en la primera capa y use la misma plantilla de botón que para aceptar.

## 5. Comprobar

- Vista previa de GTM (Tag Assistant): pestaña de consentimiento con todo «denied» al cargar y ninguna etiqueta de marketing disparada.
- Vuelva a pasar el marcador en una ventana privada sin tocar el banner: 0 trackers de marketing.
- Pulse «Rechazar», recargue y pase el marcador con «Comprobar después de rechazar»: 0 trackers.
- Con su autorización, ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) y le entrego el informe antes/después.

## Notas de Cookiebot (Usercentrics)

- Cookiebot puede bloquear scripts automáticamente; aun así, las etiquetas de Meta y TikTok dentro de GTM necesitan su propia condición de consentimiento (paso 3).
- Ponga el selector de idioma del banner en «automático» si el sitio tiene varios idiomas, y revise que las categorías (preferencias, estadística, marketing) tengan su descripción en cada idioma.

¿Prefiere que lo haga yo? Precio fijo desde US$600 [inferencia]: https://n15-correccion-consentimiento.vercel.app/es/#cotizar
