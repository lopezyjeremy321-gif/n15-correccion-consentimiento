# Guía de corrección · Complianz (WordPress)

Pasos para que Complianz (WordPress), Google Tag Manager y Consent Mode v2 trabajen juntos. Guía técnica, no asesoría legal: lo que debe decir su política de privacidad lo decide su abogado o DPO.

## Antes de tocar nada

- Haga la revisión gratuita (marcador) en una ventana privada y guarde el resultado: es su «antes».
- Haga una lista de todas las etiquetas: las de GTM, las pegadas en el tema y las que añaden plugins o apps.

## 1. Instalación

- Complianz es un plugin de WordPress: el asistente pregunta qué estadística y qué marketing usa. Responda con lo que el escaneo encontró de verdad, no con lo que cree que tiene.

## 2. Consent Mode v2 por defecto

- Las cuatro señales en «denied» antes de cualquier etiqueta de Google: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Solo el clic del visitante las cambia a «granted» (con `gtag('consent','update', …)` que envía el CMP).

## 3. Etiquetas que no son de Google

- Meta, TikTok, LinkedIn, Pinterest y similares no leen Consent Mode: en GTM, exija el consentimiento de marketing (consentimiento adicional `ad_storage` o el evento de consentimiento del CMP como activador).
- Quite cualquier copia de esos píxeles fuera de GTM.

## 4. Banner

- Active la integración con Consent Mode v2 en la configuración de estadísticas/Google y compruebe en la vista previa de GTM que las cuatro señales empiezan en «denied».

## 5. Comprobar

- Vista previa de GTM (Tag Assistant): pestaña de consentimiento con todo «denied» al cargar y ninguna etiqueta de marketing disparada.
- Vuelva a pasar el marcador en una ventana privada sin tocar el banner: 0 trackers de marketing.
- Pulse «Rechazar», recargue y pase el marcador con «Comprobar después de rechazar»: 0 trackers.
- Con su autorización, ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) y le entrego el informe antes/después.

## Notas de Complianz (WordPress)

- Si usa Google Tag Manager, dígaselo al asistente y no pegue los píxeles en el tema ni con otro plugin: Complianz envía al dataLayer sus eventos de consentimiento, que se usan como activadores en GTM.
- En el banner, deje «Denegar» visible en la primera capa con el mismo estilo que «Aceptar» (Complianz lo permite en el diseño del banner).

¿Prefiere que lo haga yo? Precio fijo desde US$600 [inferencia]: https://n15-correccion-consentimiento.vercel.app/es/#cotizar
