# Guía de corrección · OneTrust

Pasos para que OneTrust, Google Tag Manager y Consent Mode v2 trabajen juntos. Guía técnica, no asesoría legal: lo que debe decir su política de privacidad lo decide su abogado o DPO.

## Antes de tocar nada

- Haga la revisión gratuita (marcador) en una ventana privada y guarde el resultado: es su «antes».
- Haga una lista de todas las etiquetas: las de GTM, las pegadas en el tema y las que añaden plugins o apps.

## 1. Instalación

- Instalación recomendada: la plantilla de OneTrust para Google Tag Manager (o el script del dominio, una sola vez, lo más arriba posible del <head>).

## 2. Consent Mode v2 por defecto

- Las cuatro señales en «denied» antes de cualquier etiqueta de Google: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Solo el clic del visitante las cambia a «granted» (con `gtag('consent','update', …)` que envía el CMP).

## 3. Etiquetas que no son de Google

- Meta, TikTok, LinkedIn, Pinterest y similares no leen Consent Mode: en GTM, exija el consentimiento de marketing (consentimiento adicional `ad_storage` o el evento de consentimiento del CMP como activador).
- Quite cualquier copia de esos píxeles fuera de GTM.

## 4. Banner

- En la plantilla del banner, active «Rechazar todo» en la primera capa y dele el mismo estilo que «Aceptar todo».

## 5. Comprobar

- Vista previa de GTM (Tag Assistant): pestaña de consentimiento con todo «denied» al cargar y ninguna etiqueta de marketing disparada.
- Vuelva a pasar el marcador en una ventana privada sin tocar el banner: 0 trackers de marketing.
- Pulse «Rechazar», recargue y pase el marcador con «Comprobar después de rechazar»: 0 trackers.
- Con su autorización, ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) y le entrego el informe antes/después.

## Notas de OneTrust

- En OneTrust, la integración con Google Consent Mode se activa en la configuración del script o de la regla de geolocalización: active las cuatro señales y asigne cada una a su categoría (rendimiento → analytics_storage; publicidad dirigida → ad_storage, ad_user_data, ad_personalization).
- Revise las reglas de geolocalización: para el EEE y el Reino Unido, modelo de consentimiento previo (opt-in); para California y otros estados de EE. UU., modelo de exclusión con respeto de GPC si su versión lo ofrece.

¿Prefiere que lo haga yo? Precio fijo desde US$600 [inferencia]: https://n15-correccion-consentimiento.vercel.app/es/#cotizar
