---
title: "Corrección de Consent Mode v2 y cookies | Jeiperd"
description: "Revisión gratis: ¿Meta, Google o TikTok se disparan antes de que el visitante elija? Corrijo Google Tag Manager, Consent Mode v2 y su CMP. Agende 15 min."
url: "https://n15-correccion-consentimiento.vercel.app/es/correccion-consentimiento/"
lang: "es"
updated: "2026-12-04"
---

## Revisión gratuita de una página de SU sitio

Un marcador que se ejecuta en su navegador, sobre la página que tiene abierta. Lee lo que ya cargó (scripts y peticiones de trackers, cookies, el Consent Mode del dataLayer, los botones del banner, el enlace «No vender» y la señal GPC de su navegador). No pulsa nada y no me llega nada.

- Arrastre el botón de abajo a su barra de marcadores (o cree un marcador y pegue el código).
- Abra una página de su propio sitio en una ventana privada. No toque el banner de cookies.
- Pulse el marcador, confirme que es el dueño del sitio o tiene autorización para revisarlo y pulse «Revisar esta página».
- Opcional: pulse «Rechazar» en su banner, recargue, vuelva a pulsar el marcador y elija «Comprobar después de rechazar».

Revisión de consentimiento

O pegue esto en un marcador nuevo:
`javascript:(function(){var s=document.createElement('script');s.src='https://n15-correccion-consentimiento.vercel.app/escaner.js?lang=es&t='+Date.now();document.body.appendChild(s);})();`

Si la política de seguridad (CSP) de su sitio bloquea los scripts externos, el marcador no puede ejecutarse: escríbame y lo reviso con su autorización por escrito.

### Pruébelo antes en la tienda demo

La misma tienda que usó PP10, en dos versiones. En esta copia publicada la CSP bloquea Google, Meta y TikTok, así que nadie es rastreado, pero las etiquetas siguen en la página y la revisión las encuentra.

[Abrir la tienda con fallos](https://n15-correccion-consentimiento.vercel.app/tienda/mala/)[Abrir la tienda corregida](https://n15-correccion-consentimiento.vercel.app/tienda/corregida/)

### Lo que encontró la revisión en el navegador (corrida de verificación)

#### Tienda con fallos

6

hallazgos

- Trackers de marketing antes de cualquier elección
- No hay «Rechazar» en la primera capa del banner
- Consent Mode concede por defecto
- Después de «rechazar» siguen los trackers
- Consent Mode incompleto: faltan las señales v2
- Falta el enlace «No vender ni compartir mis datos»

#### Tienda corregida

0

hallazgos

Límites: una página, un momento. No ve el etiquetado del lado del servidor, las cookies HttpOnly, lo que carga dentro de iframes ni lo que cargó antes de abrir la página. Para el cuadro completo ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) en su sitio, con su autorización.

## Qué incluye la corrección

- Inventario de todas las etiquetas del sitio: qué carga, desde dónde y con qué consentimiento.
- Google Tag Manager con activadores de consentimiento: Google Ads, Meta, TikTok y los demás solo se disparan tras la elección correcta.
- Consent Mode v2: las cuatro señales (ad_storage, analytics_storage, ad_user_data, ad_personalization) denegadas por defecto y actualizadas por el clic del visitante.
- Su gestor de consentimiento (Cookiebot, OneTrust, CookieYes, Complianz…) con «Rechazar todo» en la primera capa, del mismo tamaño y estilo que «Aceptar todo».
- Señal GPC respetada y enlace «No vender ni compartir mis datos» para visitantes de EE. UU.
- Informe antes/después en español e inglés con el escáner de PP10, para enseñárselo a su cliente o a su abogado.

**Informes de ejemplo (de PP10, tienda demo):** [Informe de la tienda con fallos (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/mala/informe_es.pdf) · [Informe de la tienda corregida (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/corregida/informe_es.pdf) · [Resumen de dos páginas (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/prospeccion/prospeccion_es.pdf)

## Calcule el precio de su corrección

Responda seis preguntas y vea el plan y el precio. No se envía nada: el botón abre un correo con sus respuestas.

Plan—

Precio—

Descuento por paquete—

Total—

Plazo—

Monitoreo—

## Precios

### Esencial

**US$600**

- 1 sitio, 1 gestor de consentimiento (CMP)
- Hasta 2 etiquetas de marketing
- Rechazar en la primera capa y GPC
- Nuevo escaneo de comprobación

### Completa

**US$1.000**

- Todo lo de Esencial
- Google Tag Manager con activadores de consentimiento
- Consent Mode v2 (las 4 señales)
- Varias etiquetas (Google Ads, Meta, TikTok…)

### Varios dominios o idiomas

**US$1.500**

- Todo lo de Completa
- Hasta 3 dominios o 3 idiomas
- Banner y textos en cada idioma
- Un escaneo por dominio

Precios de apertura, a validar con los primeros clientes. Monitoreo opcional: US$49–99/mes. 10 % de descuento para clientes de mis paquetes de accesibilidad (N2) o seguridad (N4). 50 % al empezar y 50 % al entregar.

[Monitoreo de consentimiento: qué revisa el escaneo semanal](https://n15-correccion-consentimiento.vercel.app/es/monitoreo-consentimiento/)

### Paquetes combinados

### Accesibilidad + consentimiento

El paquete WCAG 2.2 AA para tiendas (N2) más esta corrección: una sola intervención en su tema, un solo informe.

[Ver el servicio](https://n02-accesibilidad-ecommerce.vercel.app/es/)

### Socio de seguridad + consentimiento

Para clientes de mi servicio mensual de seguridad (N4): la corrección con 10 % de descuento y el escaneo en el informe mensual.

[Ver el servicio](https://n04-socio-seguridad-operativa.vercel.app/es/)

## Guías de corrección por gestor de consentimiento

Paso a paso, con los ajustes que reviso en cada uno. Úselas gratis, aunque lo haga usted.

- **Cookiebot**[Guía · Cookiebot](https://n15-correccion-consentimiento.vercel.app/docs/cmp/cookiebot.es.md)
- **OneTrust**[Guía · OneTrust](https://n15-correccion-consentimiento.vercel.app/docs/cmp/onetrust.es.md)
- **CookieYes**[Guía · CookieYes](https://n15-correccion-consentimiento.vercel.app/docs/cmp/cookieyes.es.md)
- **Complianz**[Guía · Complianz](https://n15-correccion-consentimiento.vercel.app/docs/cmp/complianz.es.md)

## Lo que no hago

- Asesoría legal ni de DPO: corrijo la parte técnica; lo que dice su política lo decide su abogado
- Revisar sitios sin la autorización del dueño
- Prometer cumplimiento: el informe documenta lo que vio un navegador y cuándo
- Venderle otra suscripción que no necesita: el monitoreo es opcional

## Preguntas

### Cookiebot u OneTrust ya escanean mi sitio. ¿Para qué usted?

Sus escáneres listan cookies. No le arreglan el Google Tag Manager, la etiqueta de Meta que se dispara antes de elegir ni el Consent Mode concedido por defecto. Ese arreglo es lo que vendo, con informe antes/después.

### ¿Necesito Consent Mode v2?

Si usa audiencias o medición de Google Ads con visitantes del EEE, Google exige ad_user_data y ad_personalization desde marzo de 2024. Sin ellas, sus campañas pierden datos.

### ¿Necesita mis contraseñas?

No. Me da un usuario de Google Tag Manager y acceso a su CMP, con el rol mínimo, y lo quita al terminar.

### ¿Esto es asesoría legal?

No. Muestro lo que ve un navegador y corrijo la configuración técnica. Lo que debe decir su política de privacidad es cosa de su abogado o DPO.

### ¿Cuánto cuesta corregir los píxeles de Meta y Google que se disparan antes del consentimiento de cookies?

El Esencial cuesta US$600 para 1 sitio, 1 gestor de consentimiento y hasta 2 etiquetas de marketing; la Completa US$1.000 y la de varios dominios o idiomas US$1.500. Es precio fijo, 50 % al empezar y 50 % al entregar, con precios de apertura.

### ¿Puedo revisar gratis si mi web carga trackers antes de que el visitante acepte las cookies?

Sí. Un marcador se ejecuta en su navegador sobre la página abierta y lee trackers, cookies, Consent Mode, botones del banner, enlace «No vender» y señal GPC; no pulsa nada y no me llega nada. Cubre una página en un momento.

### ¿La corrección de consentimiento funciona con Cookiebot, OneTrust, CookieYes o Complianz?

Sí. Su gestor de consentimiento queda con «Rechazar todo» en la primera capa, del mismo tamaño y estilo que «Aceptar todo», y hay guías gratuitas paso a paso para cada uno de los cuatro.

### ¿Qué incluye la corrección de Consent Mode v2 y Google Tag Manager?

Las cuatro señales (ad_storage, analytics_storage, ad_user_data, ad_personalization) denegadas por defecto y actualizadas por el clic del visitante, más activadores para que Google Ads, Meta y TikTok solo se disparen tras la elección correcta. Va en el plan Completa de US$1.000.

### ¿Qué informe recibo después de corregir el consentimiento de cookies y puedo enseñárselo a mi abogado?

Recibe un informe antes/después en español e inglés con el escáner de PP10, para enseñárselo a su cliente o a su abogado. Documenta lo que vio un navegador y cuándo; no promete cumplimiento y no es asesoría legal.

### ¿Necesito una suscripción mensual para que el consentimiento de cookies siga bien después de la corrección?

No, el monitoreo es opcional y cuesta US$49-99 al mes: el Básico es un escaneo semanal de 1 sitio y el Plus un escaneo semanal de hasta 3 dominios con alertas.

### ¿Cuánto tarda la corrección del consentimiento de cookies y Consent Mode en un solo sitio web?

El cotizador estima 3 días hábiles para Esencial, 5 para Completa y 8 para varios dominios o idiomas. El plazo exacto se acuerda por escrito antes de empezar.

### ¿Por qué usar Google Analytics o Google Ads pasa mi cotización al plan Completa?

Porque las etiquetas de Google necesitan Consent Mode v2 con las cuatro señales denegadas por defecto, y eso va en Completa por US$1.000. Un solo sitio con hasta 2 etiquetas de marketing que no son de Google cabe en Esencial por US$600.

### ¿Qué pasa si mi empresa tiene más de tres dominios o más de tres idiomas en la web?

Entonces el cotizador muestra un plan a medida en lugar de un precio. El plan de varios dominios o idiomas cubre hasta 3 dominios o 3 idiomas; lo que pase de ahí se cotiza aparte.

### ¿Hay descuento en la corrección si ya pago su servicio de accesibilidad o de seguridad?

Sí, los clientes del paquete de accesibilidad (N2) o del servicio mensual de seguridad (N4) tienen un 10 % de descuento en la corrección. El cotizador lo aplica al responder esa pregunta.

### ¿Cómo funciona el anticipo del 50 % de la corrección de consentimiento al pagar?

Lo marcado como anticipo del 50 % se paga dos veces con Creem: una al empezar y otra al entregar el informe antes/después, con el mismo enlace de pago.

### ¿Recibo una factura en regla con los impuestos resueltos al pagar la corrección?

Sí. El pago se hace con Creem, que actúa como comerciante registrado y se encarga de impuestos y facturas. Los precios son en dólares estadounidenses.

### ¿Puedo cancelar el monitoreo de consentimiento cuando quiera?

Sí, el monitoreo es mensual y sin permanencia. Se cancela por correo y el cobro se detiene al mes siguiente.

### ¿Qué revisa exactamente cada semana el monitoreo opcional del consentimiento?

Un escaneo programado de su sitio verificado que compara resultados en el tiempo y envía una alerta por correo cuando aparece un tracker nuevo antes del consentimiento. El Básico cubre 1 sitio; el Plus, hasta 3 dominios.

### ¿Cómo comprueba que el dominio es mío antes de escanearlo o monitorearlo?

Usted da una autorización por escrito y publica un token de verificación en el dominio, como etiqueta meta o como un archivo pequeño en /.well-known. Solo se escanea el sitio de un cliente después de ambos pasos.

### ¿Qué pasa con mis accesos a Google Tag Manager y al CMP al entregar la corrección?

Usted retira los accesos y la retirada queda confirmada por escrito en la entrega. Los informes y accesos no se publican ni se comparten, y se borran al final salvo que contrate el monitoreo.

### ¿Qué no incluye la corrección de consentimiento a precio fijo?

Asesoría legal o de DPO, la redacción de su política de privacidad, el etiquetado del lado del servidor (se cotiza aparte) y los cambios que usted, sus proveedores o sus plugins hagan después de la entrega.

### ¿Puede corregir el consentimiento en un contenedor de Google Tag Manager del lado del servidor?

El etiquetado del lado del servidor queda fuera del alcance a precio fijo y se cotiza aparte. El marcador gratuito tampoco ve las etiquetas del servidor, así que necesita una revisión aparte.

### ¿Por qué mi píxel de Meta se sigue disparando después de que el visitante pulsa Rechazar?

Normalmente porque hay una copia del píxel pegada en el tema o añadida por un plugin o app fuera de Google Tag Manager, o porque la etiqueta de GTM no tiene condición de consentimiento. La corrección pasa todas las etiquetas a GTM y quita las copias.

### ¿Las etiquetas de Meta, TikTok y LinkedIn leen por sí solas el Consent Mode de Google?

No. El Consent Mode lo leen las etiquetas de Google; las de Meta, TikTok, LinkedIn, Pinterest y similares necesitan su propia condición de consentimiento de marketing en Google Tag Manager o se disparan igual.

### ¿Qué diferencia hay entre el Consent Mode básico y el avanzado?

En el modo básico las etiquetas de Google no cargan hasta que el visitante consiente. En el avanzado cargan con el estado denegado y envían pings limitados sin cookies. Cuál conviene a su sitio se decide con quien lleve su política de privacidad.

### ¿Qué controla cada señal: ad_storage, analytics_storage, ad_user_data y ad_personalization?

ad_storage cubre las cookies de publicidad, analytics_storage las de analítica, ad_user_data si se envían datos del usuario a Google para anuncios y ad_personalization si pueden usarse para anuncios personalizados y remarketing.

### ¿Qué es la señal Global Privacy Control y la corrección hace que mi web la respete?

GPC es un ajuste del navegador que indica a los sitios que el visitante no quiere que se vendan ni compartan sus datos. La corrección configura su sitio para respetarla; si una ley concreta se lo exige es una pregunta para su abogado.

### ¿Quién ve el enlace «No vender ni compartir mis datos» que añade la corrección?

Se configura para los visitantes de EE. UU. La revisión gratuita solo marca que falta cuando la página carga etiquetas de publicidad.

### ¿Por qué «Rechazar todo» debe estar en la primera capa y verse igual que «Aceptar todo»?

Las autoridades europeas de protección de datos han dicho que rechazar debe ser tan fácil como aceptar, así que un «Rechazar» escondido o más pequeño es un problema frecuente. La corrección pone ambos botones en la primera capa con el mismo tamaño y estilo; esto no es asesoría legal.

### ¿Por qué la revisión gratuita pide usar una ventana privada del navegador?

Porque si la página ya guardó una elección de cookies, deja de mostrar lo que carga antes de que el visitante decida. Una ventana privada muestra el estado de primera visita, que es lo que necesita la revisión.

### ¿Cómo pruebo que pulsar «Rechazar» de verdad detiene los trackers en mi sitio?

Pulse «Rechazar» en su banner, recargue la página, vuelva a pulsar el marcador y elija «Comprobar después de rechazar». La primera captura se guarda en el almacenamiento de sesión de su propio sitio para comparar las dos.

### ¿Qué pasa si la política de seguridad de mi web bloquea el marcador gratuito?

Si su CSP bloquea scripts externos, el marcador no puede ejecutarse. Escríbame y reviso el sitio con su autorización por escrito.

### ¿Qué es el escáner PP10 y en qué se diferencia del marcador gratuito?

PP10 es el escáner completo que paso por su sitio con su autorización: cinco escenarios, con y sin GPC, e informes PDF en español e inglés. El marcador solo ve una página en un momento.

### ¿Puedo ver un informe de consentimiento de ejemplo antes de pagar nada?

Sí, la página enlaza tres PDF de ejemplo hechos por PP10 sobre la tienda demo: el informe de la tienda rota, el de la tienda corregida y un resumen de dos páginas.

### ¿La tienda del ejemplo antes y después es un cliente real?

No. Moda Guayacán es una tienda demo inventada con identificadores falsos, y en la copia publicada la CSP bloquea Google, Meta y TikTok para que nadie quede rastreado.

### ¿Qué problemas encontró la revisión en la tienda demo rota?

Seis hallazgos: trackers de marketing antes de elegir, sin «Rechazar» en la primera capa, Consent Mode concedido por defecto, trackers presentes tras rechazar, señales v2 incompletas y sin enlace «No vender ni compartir». La tienda corregida tuvo cero.

### ¿Puedo arreglar mi banner de cookies yo mismo con sus guías gratuitas en vez de contratarle?

Sí, las guías de Cookiebot, OneTrust, CookieYes y Complianz son de uso libre. Cubren el inventario de etiquetas, los valores por defecto de Consent Mode, las condiciones para etiquetas que no son de Google, el banner y cómo comprobar el resultado.

### ¿Por qué aparecen cookies de Google Analytics antes de que el visitante pulse nada en mi web?

Normalmente el Consent Mode está concedido por defecto o hay un fragmento gtag en el tema que carga antes que el gestor de consentimiento. La corrección deja las cuatro señales denegadas antes de cualquier etiqueta de Google y solo el clic del visitante las cambia.

### ¿Bajarán mis cifras de Google Ads y de analítica después de corregir el consentimiento?

Algunas cifras pueden bajar, porque los visitantes que rechazan dejan de rastrearse con cookies; ese es el objetivo de la corrección. Enviar bien las señales v2 es lo que permite a Google usar los datos de quienes sí consienten.

### ¿Redacta o actualiza usted el texto de mi política de cookies y de privacidad?

No. El texto de la política, la base legal de cada uso de datos y las decisiones de cumplimiento son suyas y de su asesor legal; yo corrijo la configuración técnica.

### Tengo una agencia: ¿puede corregir el seguimiento con consentimiento en la web de un cliente?

Sí, con la autorización por escrito del dueño del sitio, y el informe antes/después en español e inglés está pensado para enseñárselo a su cliente. No reviso sitios sin el permiso del dueño.

### ¿Qué pasa si un plugin añade un píxel de seguimiento nuevo después de la entrega?

Los cambios que usted, sus proveedores o sus plugins hagan después de la entrega quedan fuera de la corrección. El monitoreo opcional envía una alerta por correo cuando aparece un tracker nuevo antes del consentimiento.

### ¿Responde usted si mi web recibe una multa de privacidad después de la corrección?

No. Los términos en borrador excluyen multas, sanciones y pérdida de rendimiento de campañas, y limitan la responsabilidad total a lo pagado en los 12 meses anteriores. El informe documenta lo que vio un navegador; no promete cumplimiento.

### ¿Dónde está usted y en qué idiomas trabaja?

Soy Jeremy López, de Jeiperd Solutions, en República Dominicana (UTC-4), y trabajo en español e inglés. Los informes se entregan en los dos idiomas.

### ¿Cómo obtengo un precio exacto para corregir el consentimiento de mi sitio?

Responda las seis preguntas del cotizador de la página; muestra plan, precio, descuento y plazo, y su botón abre un correo con sus respuestas. También puede reservar una llamada de 15 minutos.

### ¿Qué significa «nuevo escaneo de comprobación» en el plan Esencial?

Después de la corrección vuelvo a escanear el sitio para que el resultado «después» muestre si aún cargan trackers antes de elegir. Ese escaneo se compara con el de «antes» en el informe.

### ¿Qué archivos recibo cuando termina la corrección de consentimiento?

El escaneo «después», un archivo de alertas y otro de diferencias con los hallazgos resueltos, los informes PDF en español e inglés y la confirmación por escrito de que se retiraron mis accesos.

### ¿El plan Completa maneja juntas las etiquetas de TikTok, LinkedIn y Google Ads?

Sí, Completa cubre varias etiquetas de marketing como Google Ads, Meta y TikTok, cada una configurada en Google Tag Manager para dispararse solo tras la elección de consentimiento correcta.

### ¿Qué añade el plan de varios idiomas para una web en español e inglés?

El banner de consentimiento y sus textos en cada idioma, y un escaneo por dominio, para hasta 3 dominios o 3 idiomas. Cuesta US$1.500.

### ¿Cuántos trackers y gestores de consentimiento reconoce la revisión?

El motor que viene de PP10 tiene firmas de 20 proveedores de seguimiento y 8 gestores de consentimiento, y el marcador del navegador aplica las mismas reglas a una sola captura.

### ¿La herramienta de revisión de consentimiento es de código abierto?

Sí, el repositorio está publicado en GitHub con licencia MIT, y las fuentes tienen licencia SIL OFL 1.1.

### ¿Esta página de corrección de consentimiento usa cookies o píxeles de seguimiento?

No. La página no usa cookies, analítica ni píxeles de publicidad, y sus fuentes se sirven desde el mismo sitio; puede comprobarlo con el marcador.

### ¿Qué es el combo de accesibilidad más consentimiento?

El paquete de tienda WCAG 2.2 AA (N2) más esta corrección de consentimiento, hechos en una sola visita a su tema y con un solo informe.

### Mi tienda solo vende en EE. UU.: ¿me sirve igual la corrección de consentimiento?

Puede servirle: la corrección respeta la señal GPC y añade un enlace «No vender ni compartir» para visitantes de EE. UU., además del banner y las etiquetas. Qué leyes estatales le aplican lo decide su abogado.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [Consent fix · Essential · 50% deposit · US$300](https://www.creem.io/payment/prod_5vmgvkG1uVnokIgQPyWZUJ)
- [Consent fix · Complete · 50% deposit · US$500](https://www.creem.io/payment/prod_4tl0RRRDUK08RVDIWT4oQv)
- [Consent fix · multi-domain or multi-language · 50% deposit · US$750](https://www.creem.io/payment/prod_6jonzsbt1t1wSYtU3VtzTh)
- [Consent monitoring · Basic · US$49/mes](https://www.creem.io/payment/prod_7iR2i0Y0YX4rSQvvefefAq)
- [Consent monitoring · Plus · US$99/mes](https://www.creem.io/payment/prod_2QU7hZT4VGMseMd3SSsv6X)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
