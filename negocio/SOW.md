# Alcance de trabajo (plantilla) · Corrección de consentimiento

Cliente: {cliente} · Dominio(s): {dominios} · Plan: {plan} · Precio: US${precio} [inferencia, Jeremy debe aprobarlo] · Plazo: {dias} días hábiles

## Antes de empezar
1. Autorización por escrito del dueño del sitio y token de verificación publicado (`python -c "from correccion.monitor import token_propiedad; print(token_propiedad('dominio', SECRETO))"`; el secreto vive fuera del repo).
2. Accesos con rol mínimo: Google Tag Manager (publicar), CMP (editor), tema/CMS si hay píxeles pegados.
3. Escaneo «antes» con `python -m consent_check escanear URL --token TOKEN --nombre cliente` (cinco escenarios, PDF ES/EN).

## Trabajo
- Inventario de etiquetas; mover todas a GTM; quitar copias del tema y de plugins.
- Consent Mode v2: las 4 señales denegadas por defecto; actualización desde el CMP.
- Etiquetas que no son de Google con condición de consentimiento de marketing.
- Banner: «Rechazar todo» en la primera capa, mismo peso que «Aceptar todo»; GPC respetado; enlace «No vender ni compartir».
- Guía del CMP correspondiente en `docs/cmp/`.

## Entrega
- Escaneo «después», `alertas.json` y `diferencias.json` (hallazgos resueltos), informes PDF ES/EN.
- Retirada de accesos confirmada por escrito.

## Fuera de alcance
Asesoría legal o de DPO, textos de la política de privacidad, etiquetado del lado del servidor (se cotiza aparte), cambios posteriores del cliente o de sus plugins.
