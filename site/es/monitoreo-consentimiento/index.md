---
title: "Monitoreo de consentimiento de cookies | Jeiperd"
description: "Escaneo semanal de su sitio: trackers que cargan antes de elegir o tras Rechazar. Básico US$49 o Plus US$99 al mes, sin permanencia. Agende 15 minutos."
url: "https://n15-correccion-consentimiento.vercel.app/es/monitoreo-consentimiento/"
lang: "es"
updated: "2026-12-04"
---

## Planes

### Básico · US$49/mes

Escaneo semanal de 1 sitio verificado.

### Plus · US$99/mes

Escaneo semanal de hasta 3 dominios, con alertas.

## Qué revisa cada escaneo

- Un tracker de marketing nuevo que carga antes del consentimiento, sin tocar el banner, con y sin la señal GPC del navegador.
- Un hallazgo nuevo frente al escaneo anterior, como Consent Mode concedido por defecto o un «Rechazar» escondido.
- Trackers que siguen cargando después de que el visitante rechaza.
- Hallazgos resueltos desde el escaneo anterior.

## Cómo empieza

- Autorización por escrito del dueño del sitio.
- Usted publica un token de propiedad en su sitio: una etiqueta meta llamada n15-verificacion o el archivo /.well-known/n15-verificacion.txt. Sin el token no se escanea nada.
- Cada escaneo se guarda con su fecha en el historial de su sitio y se compara con el anterior.
- Cuando aparece un tracker nuevo antes del consentimiento, recibe una alerta por correo.

## Probado con la tienda demo de PP10

Demo sin red con los dos escaneos reales que PP10 hizo de su tienda demo: pasar de la versión con fallos a la corregida muestra 7 hallazgos resueltos; volver de la corregida a la que falla genera 6 alertas de trackers nuevos antes del consentimiento.

[PP10](https://pp10-verificador-consentimiento.vercel.app/es/)

## Condiciones

- Mensual y sin permanencia: se cancela por correo y el cobro se detiene el mes siguiente.
- Sus accesos y escaneos se guardan solo mientras dura el monitoreo y se borran al terminar.
- El pago se hace con Creem, comercio registrado.

### Lo que no incluye

- Corregir lo que encuentre el escaneo: eso es la corrección a precio fijo
- Etiquetado del lado del servidor, que un escaneo de navegador no ve
- Escanear sitios sin la autorización del dueño
- Asesoría legal ni promesa de cumplimiento

[¿Necesita antes la corrección? Corrección de Consent Mode v2 y del banner de cookies](https://n15-correccion-consentimiento.vercel.app/es/correccion-consentimiento/)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Preguntas frecuentes

### ¿Qué es el monitoreo del consentimiento de cookies?

Un escaneo programado de su sitio que comprueba si los trackers de marketing cargan antes de que el visitante elija, o siguen cargando después de rechazar, y compara cada resultado con el escaneo anterior.

### ¿Cuánto cuesta al mes el monitoreo de consentimiento?

Básico cuesta US$49 al mes por un escaneo semanal de 1 sitio verificado. Plus cuesta US$99 al mes por un escaneo semanal de hasta 3 dominios, con alertas.

### ¿Qué diferencia hay entre los planes Básico y Plus de monitoreo?

Básico cubre 1 sitio verificado. Plus cubre hasta 3 dominios e incluye alertas. Los dos escanean cada semana.

### ¿Cada cuánto se ejecuta el escaneo del monitoreo?

Una vez por semana, en los dos planes.

### ¿Por qué los trackers volverían a dispararse antes del consentimiento después de una corrección?

Los sitios cambian: un plugin nuevo, un píxel pegado en el tema, una etiqueta añadida en Google Tag Manager sin el activador de consentimiento o una actualización del CMP. Cualquiera puede deshacer una configuración correcta.

### ¿Qué genera una alerta en el monitoreo de consentimiento?

Un tracker de marketing que en el escaneo anterior no cargaba antes del consentimiento y ahora sí, sin tocar el banner, con o sin la señal GPC del navegador.

### ¿El monitoreo también revisa qué pasa después de que el visitante pulsa Rechazar?

Sí. Marca los trackers que siguen cargando después de que el visitante rechaza.

### ¿Qué es la señal GPC y por qué el escaneo prueba con ella?

Global Privacy Control es un ajuste del navegador que indica a los sitios que el visitante se opone a la venta o cesión de sus datos. El escaneo revisa el comportamiento con y sin ella, porque muchos sitios la ignoran.

### ¿Cómo verifica que el sitio es mío antes de monitorearlo?

Usted da su autorización por escrito y publica un token de propiedad en el sitio, como etiqueta meta llamada n15-verificacion o en el archivo /.well-known/n15-verificacion.txt.

### ¿Qué pasa si se quita el token de propiedad de mi sitio?

Sin el token no se ejecuta ningún escaneo. Así nadie puede monitorear un sitio que no es suyo.

### ¿El token de propiedad es un secreto que debo proteger?

No. Está pensado para ser público en su sitio. Se genera por dominio a partir de un secreto que guardo yo, así que solo prueba que el dominio se verificó.

### ¿Necesita acceso a Google Tag Manager o a mi CMP para el monitoreo?

No. El escaneo carga su sitio en un navegador como lo haría un visitante. El acceso solo hace falta para la corrección, no para el monitoreo.

### ¿El monitoreo de consentimiento corrige los problemas que encuentra?

No. El monitoreo detecta e informa. La corrección es el servicio a precio fijo, o puede hacerla su propio equipo.

### ¿Necesito la corrección antes de poder contratar el monitoreo?

El monitoreo se vende aparte. Es más útil cuando el sitio ya está bien configurado, para que cada escaneo muestre cuándo algo se vuelve a romper.

### ¿Puedo cancelar el monitoreo de consentimiento cuando quiera?

Sí. Es mensual y sin permanencia: se cancela por correo y el cobro se detiene el mes siguiente.

### ¿Cómo pago el monitoreo de consentimiento?

Con Creem, el comercio registrado, desde el enlace de la página. Es una suscripción mensual.

### ¿Qué pasa con mi historial de escaneos cuando cancelo?

Sus accesos y escaneos se guardan solo mientras dura el monitoreo y se borran al terminar.

### ¿Se guarda el historial de cada semana?

Sí. Cada escaneo se guarda con su fecha en el historial de su sitio y el siguiente se compara con él.

### ¿Qué escáner usa el monitoreo de consentimiento?

El motor de PP10, el proyecto público de verificación del consentimiento enlazado en la página.

### ¿El monitoreo se ha probado en una tienda real?

En la tienda demo de PP10, no en un cliente. Con sus dos escaneos reales, pasar de la versión con fallos a la corregida mostró 7 hallazgos resueltos, y volver atrás generó 6 alertas de tracker nuevo.

### ¿Qué trackers puede detectar el monitoreo?

Las etiquetas de marketing y analítica que reconoce el motor de PP10, como Meta, Google y TikTok, con sus peticiones y cookies.

### ¿El monitoreo puede ver el etiquetado del lado del servidor?

No. Ve lo que ve un navegador. Las etiquetas que se envían desde su servidor no aparecen en un escaneo de navegador.

### ¿El monitoreo revisa la configuración de Consent Mode v2?

Informa de hallazgos nuevos frente al escaneo anterior, y entre los hallazgos del motor de PP10 está el Consent Mode concedido por defecto.

### ¿El escaneo del monitoreo hará más lento mi sitio o lo afectará?

Carga las páginas como lo haría el navegador de un visitante, una vez por semana, así que la carga es parecida a unas pocas visitas.

### ¿El monitoreo pulsa Aceptar en mi banner de cookies?

Los escaneos incluyen escenarios sin tocar el banner y después de rechazar, que son los que muestran trackers que se disparan sin consentimiento.

### ¿Puedo monitorear una tienda Shopify o WooCommerce?

El escaneo funciona en cualquier sitio público cuyo dueño lo autorice y publique el token de propiedad, sea cual sea la plataforma.

### ¿Cuántos dominios puedo monitorear con el plan Plus?

Hasta 3 dominios.

### ¿Y si tengo más de 3 dominios para monitorear?

Plus cubre hasta 3. Si son más, escríbame antes de suscribirse para acordar el alcance.

### ¿El monitoreo cubre todas las páginas de mi sitio?

Escanea el sitio verificado de forma programada; no recorre todas las URL. Si algunas páginas importan más, como el pago, dígalo al contratar.

### ¿El monitoreo es lo mismo que el escaneo que trae Cookiebot u OneTrust?

No. Esos escáneres listan las cookies que encuentran. Este monitoreo comprueba cuándo se disparan los trackers respecto a la elección del visitante y avisa de los nuevos antes del consentimiento.

### ¿El monitoreo hace que mi sitio cumpla el RGPD o la CCPA?

No. Documenta lo que vio un navegador y cuándo. No es asesoría legal ni promete cumplimiento.

### ¿Puedo enseñar los resultados del monitoreo a mi abogado o DPO?

Sí. El historial muestra escaneos y hallazgos con fecha, lo que puede ayudar a su abogado o DPO a ver cómo se comportó el sitio con el tiempo.

### ¿Quién recibe la alerta por correo?

El contacto que indique al suscribirse, normalmente el dueño del sitio o quien gestiona sus etiquetas.

### ¿Qué hago cuando recibo una alerta de tracker nuevo?

Busque la etiqueta que cambió, a menudo un plugin nuevo o una etiqueta añadida sin activador de consentimiento, y corríjala o quítela. Las guías por CMP de la página principal son gratuitas.

### ¿Sirve el monitoreo si hago poca publicidad?

Depende de cuánto cambie su sitio. Si las etiquetas casi no cambian, la revisión gratuita de una página después de cada cambio puede bastar; el monitoreo es opcional.

### ¿Qué diferencia hay entre la revisión gratuita con marcador y el monitoreo?

La revisión gratuita se ejecuta una vez en su navegador sobre una página que usted abre. El monitoreo se ejecuta de forma programada, guarda un historial con fecha y avisa de trackers nuevos.

### ¿Hay descuento en el monitoreo para clientes de otros servicios de Jeiperd?

El 10 % de descuento por paquete de la página principal se aplica a la corrección para clientes de los paquetes de accesibilidad o seguridad. No figura descuento en el monitoreo.

### ¿El monitoreo pone cookies a mis visitantes?

No. El escaneo se ejecuta en un navegador aparte, de mi lado; no añade nada a los navegadores de sus visitantes.

### ¿El monitoreo puede detectar un botón Rechazar escondido?

El motor de PP10 revisa los botones del banner, y un hallazgo nuevo, como un Rechazar ausente o escondido en la primera capa, aparece cuando cambia entre escaneos.

### ¿El monitoreo revisa el enlace No vender ni compartir para visitantes de EE. UU.?

El motor de PP10 incluye ese enlace entre sus hallazgos, así que si desaparece aparece como hallazgo nuevo.

### ¿Qué significa un hallazgo resuelto en el historial del monitoreo?

Algo que se marcó en el escaneo anterior ya no aparece. Confirma que una corrección funcionó.

### ¿Por qué el primer escaneo es distinto de los siguientes?

Como no hay escaneo anterior con qué comparar, el primero informa cada hallazgo de gravedad alta tal cual. Los siguientes informan solo lo que cambió.

### ¿Monitorea sitios sin permiso del dueño?

Nunca. Solo sitios cuyo dueño lo autorizó por escrito y publicó el token de propiedad.

### ¿Una agencia puede monitorear los sitios de sus clientes?

Sí, si cada dueño da autorización por escrito y publica el token de propiedad. Plus cubre hasta 3 dominios.

### ¿El monitoreo funciona si mi sitio bloquea scripts externos con una CSP?

Sí. A diferencia de la revisión con marcador, el escaneo programado no inyecta un script en su página, así que su CSP no lo bloquea.

### ¿Dónde se guardan los datos de mi monitoreo?

En el historial de escaneos de su sitio, de mi lado, solo mientras dura el monitoreo, y se borran al terminar. No se publican ni se comparten.

### ¿Puedo pasar de Básico a Plus más adelante?

Sí. Cancele Básico por correo y suscríbase a Plus con su enlace; los dos son mensuales y sin permanencia.

### ¿Quién está detrás del servicio de monitoreo de consentimiento?

Jeremy López, de Jeiperd Solutions, en República Dominicana (UTC-4).

### ¿Por qué a Google le importa que las etiquetas de anuncios respeten el consentimiento?

Para visitantes del EEE, Google pide a los anunciantes que usan sus funciones de anuncios enviar señales de consentimiento como ad_user_data y ad_personalization. Las etiquetas que se disparan sin consentimiento pueden romper esa configuración.

### ¿El monitoreo puede decirme qué cambio de mi sitio provocó un tracker nuevo?

Le dice qué tracker apareció y en qué escaneo, con su fecha. Relacionarlo con el cambio que hizo esa semana, como un plugin o una etiqueta nueva, suele ser rápido.
