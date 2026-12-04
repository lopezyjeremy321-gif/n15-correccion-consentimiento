"""Genera site/: página EN (/ y /consent-fix/) y ES (/es/ y /es/correccion-consentimiento/), términos y privacidad EN/ES,
las guías por CMP, la tienda demo de PP10 (rota y corregida) y el escáner gratuito (site/escaner.js = firmas + textos +
motor.js + escaner-ui.js). La cabecera «la línea del clic» usa los escaneos reales de PP10 (datos/pp10/).
Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from consent_check import analisis as A  # noqa: E402
from correccion import cotizador as C  # noqa: E402
from correccion import motor as MO  # noqa: E402

SITE = ROOT / "site"
URL = "https://n15-correccion-consentimiento.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n15-correccion-consentimiento"
PP10 = "https://pp10-verificador-consentimiento.vercel.app"
N02 = "https://n02-accesibilidad-ecommerce.vercel.app"
N04 = "https://n04-socio-seguridad-operativa.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
CMPS = [("cookiebot", "Cookiebot"), ("onetrust", "OneTrust"), ("cookieyes", "CookieYes"), ("complianz", "Complianz")]
LEGAL = {"en": {"terms": ("/terms/", "TERMINOS-EN.md"), "privacy": ("/privacy/", "PRIVACIDAD-EN.md")},
         "es": {"terms": ("/es/terminos/", "TERMINOS-ES.md"), "privacy": ("/es/privacidad/", "PRIVACIDAD-ES.md")}}


def marcador(lang: str) -> str:
    return ("javascript:(function(){var s=document.createElement('script');s.src='" + URL + "/escaner.js?lang=" + lang
            + "&t='+Date.now();document.body.appendChild(s);})();")


T = {
    "en": {
        "path": "/consent-fix/", "other": "/es/correccion-consentimiento/", "ol": "Español",
        "title": "Cookie banner and Consent Mode v2 fix · free check, fixed price",
        "desc": "Free one-page check you run on your own site: do Meta, Google or TikTok fire before visitors choose? If so, I fix it at a fixed price: Google Tag Manager, Consent Mode v2 and your consent manager set up right.",
        "skip": "Skip to content", "tag": "Jeremy López · Jeiperd Solutions",
        "h1": "Consent Mode v2 and cookie banner fix for your website",
        "hero": "Do your Meta and Google pixels fire before visitors click “Accept”? Run the free one-page check on your own site. If it finds trackers loading before the choice, a hidden “Reject” or Consent Mode granted by default, I fix it for a fixed price: Google Tag Manager, Consent Mode v2 and your consent manager (CMP) set up right. No new subscription.",
        "cta": "Run the free check", "cta2": "Book 15 minutes",
        "linea_h": "The click line: what loads before and after the visitor chooses",
        "linea_n": "Real measurement by the PP10 scanner on its demo store (fake IDs, from 127.0.0.1), “accept” scenario: requests and cookies per provider before and after the click.",
        "antes": "before the click", "clic": "click", "despues": "after the click", "nada": "nothing loads",
        "rota": "Broken store", "bien": "Fixed store", "req": "{n} req.",
        "scan_h": "Free check of one page of YOUR site",
        "scan_p": "A bookmark that runs in your browser, on the page you have open. It reads what already loaded (tracker scripts and requests, cookies, the Consent Mode settings in the dataLayer, the banner buttons, the “Do Not Sell” link, your browser’s GPC signal). It clicks nothing, and nothing is sent to me.",
        "pasos": ["Drag the button below to your bookmarks bar (or create a bookmark and paste the code).",
                  "Open a page of your own site in a private window. Don’t touch the cookie banner.",
                  "Click the bookmark, confirm you own the site or are authorized to check it, and press “Check this page”.",
                  "Optional: click “Reject” in your banner, reload, click the bookmark again and press “Check after rejecting”."],
        "boton": "Consent check", "copiar": "Or paste this into a new bookmark:",
        "csp": "If your site’s security policy (CSP) blocks external scripts, the bookmark can’t run: write to me and I’ll check it with your written authorization.",
        "demo_h": "Try it first on the demo store", "demo_p": "The same store PP10 used, in two versions. In this published copy the CSP blocks Google, Meta and TikTok, so nobody is tracked, but the tags are still in the page and the check finds them.",
        "ir_rota": "Open the broken store", "ir_bien": "Open the fixed store",
        "visto": "What the checker found in the browser (verification run)", "hallazgos": "findings", "sin_datos": "Run scripts/verify_site.py to fill this in.",
        "limites": "Limits: one page, one moment. It can’t see server-side tagging, HttpOnly cookies, what loads inside iframes, or what loaded before you opened the page. For the full picture I run the PP10 scanner (five scenarios, with and without GPC) on your site with your authorization.",
        "fix_h": "What the fix includes",
        "fix": ["Inventory of every tag on the site: what loads, from where, and under which consent.",
                "Google Tag Manager with consent triggers: Google Ads, Meta, TikTok and the rest only fire after the right choice.",
                "Consent Mode v2: all four signals (ad_storage, analytics_storage, ad_user_data, ad_personalization) denied by default and updated by the visitor’s click.",
                "Your consent manager (Cookiebot, OneTrust, CookieYes, Complianz…) with “Reject all” on the first layer, same size and style as “Accept all”.",
                "GPC signal honored and a “Do Not Sell or Share” link for US visitors.",
                "Before/after report in English and Spanish from the PP10 scanner, so you can show it to your client or your lawyer."],
        "ej_h": "Sample reports (from PP10, demo store)", "ej": [("informes/mala/informe_en.pdf", "Broken store report (PDF)"), ("informes/corregida/informe_en.pdf", "Fixed store report (PDF)"), ("informes/prospeccion/prospeccion_en.pdf", "Two-page summary (PDF)")],
        "cot_h": "Price your fix", "cot_p": "Answer six questions to see the plan and the price. Nothing is sent: the button opens an email with your answers.",
        "f": {"dominios": "How many domains?", "idiomas": "How many languages on the site?", "etiquetas": "How many marketing tags (Google Ads, Meta, TikTok, LinkedIn…)?",
              "consent_mode": "Do you use Google Analytics or Google Ads?", "combo": "Are you already a client of my accessibility (N2) or security (N4) service?", "monitoreo": "Optional monitoring"},
        "si": "Yes", "no": "No", "mon": {"no": "No monitoring", "basico": "Basic · weekly scan, 1 site", "plus": "Plus · weekly scan, up to 3 domains, alerts"},
        "out": {"plan": "Plan", "precio": "Price", "descuento": "Bundle discount", "total": "Total", "dias": "Timeline", "monitoreo": "Monitoring"},
        "txt": {"dias": "{d} business days", "mes": "{p}/month", "sin_monitoreo": "not included", "a_medida": "Custom quote", "consultar": "let’s talk", "asunto": "Consent fix quote"},
        "cot_btn": "Email me this quote",
        "price_h": "Prices", "price_n": "Opening prices, to be validated with the first clients. Optional monitoring: US$49–99/month. 10% off for clients of my accessibility (N2) or security (N4) packages. 50% to start, 50% on delivery.",
        "combo_h": "Bundles", "combo": [("Accessibility + consent", "The WCAG 2.2 AA store package (N2) plus this fix: one visit to your theme, one report.", N02), ("Security partner + consent", "For clients of my monthly security service (N4): the fix with 10% off and the scan in the monthly report.", N04)],
        "guias_h": "Fix guides by consent manager", "guias_p": "Step by step, with the settings I check in each one. Free to use, even if you do it yourself.",
        "no_h": "What I don’t do", "nohago": ["Legal advice or DPO services: I fix the technical part; your lawyer decides what your policy says", "Check sites without the owner’s authorization", "Promise compliance: the report documents what a browser saw, and when", "Sell you another subscription you don’t need: monitoring is optional"],
        "faq_h": "Questions",
        "faq": [("Cookiebot or OneTrust already scan my site. Why you?", "Their scanners list cookies. They don’t fix your Google Tag Manager, your Meta tag firing before the choice or a Consent Mode granted by default. That fix is what I sell, with a before/after report."),
                ("Do I need Consent Mode v2?", "If you use Google Ads audiences or measurement with visitors from the EEA, Google requires ad_user_data and ad_personalization since March 2024. Without them, your campaigns lose data."),
                ("Do you need my passwords?", "No. You give me a Google Tag Manager user and access to your CMP, with the minimum role, and remove it when we finish."),
                ("Is this legal advice?", "No. I show what a browser sees and fix the technical setup. What your privacy policy should say is for your lawyer or DPO.")],
        "legal_terms": "Terms", "legal_privacy": "Privacy", "contacto": "Contact",
        "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "volver": "Back to the main page", "mon_mas": "Consent monitoring: what the weekly scan checks",
    },
    "es": {
        "path": "/es/correccion-consentimiento/", "other": "/consent-fix/", "ol": "English",
        "title": "Corrección de cookies y Consent Mode v2 · revisión gratis, precio fijo",
        "desc": "Revisión gratuita de una página que usted ejecuta en su propio sitio: ¿Meta, Google o TikTok se disparan antes de que el visitante elija? Si es así, lo corrijo a precio fijo: Google Tag Manager, Consent Mode v2 y su gestor de consentimiento bien configurados.",
        "skip": "Saltar al contenido", "tag": "Jeremy López · Jeiperd Solutions",
        "h1": "Corrección de Consent Mode v2 y del banner de cookies de su web",
        "hero": "¿Sus píxeles de Meta y Google se disparan antes de que el visitante pulse «Aceptar»? Ejecute la revisión gratuita de una página en su propio sitio. Si encuentra trackers que cargan antes de elegir, un «Rechazar» escondido o Consent Mode concedido por defecto, lo corrijo a precio fijo: Google Tag Manager, Consent Mode v2 y su gestor de consentimiento (CMP) bien configurados. Sin otra suscripción.",
        "cta": "Hacer la revisión gratis", "cta2": "Agenda 15 minutos",
        "linea_h": "La línea del clic: qué carga antes y después de que el visitante elija",
        "linea_n": "Medición real del escáner de PP10 en su tienda demo (identificadores falsos, desde 127.0.0.1), escenario «aceptar»: peticiones y cookies por proveedor antes y después del clic.",
        "antes": "antes del clic", "clic": "clic", "despues": "después del clic", "nada": "no carga nada",
        "rota": "Tienda con fallos", "bien": "Tienda corregida", "req": "{n} pet.",
        "scan_h": "Revisión gratuita de una página de SU sitio",
        "scan_p": "Un marcador que se ejecuta en su navegador, sobre la página que tiene abierta. Lee lo que ya cargó (scripts y peticiones de trackers, cookies, el Consent Mode del dataLayer, los botones del banner, el enlace «No vender» y la señal GPC de su navegador). No pulsa nada y no me llega nada.",
        "pasos": ["Arrastre el botón de abajo a su barra de marcadores (o cree un marcador y pegue el código).",
                  "Abra una página de su propio sitio en una ventana privada. No toque el banner de cookies.",
                  "Pulse el marcador, confirme que es el dueño del sitio o tiene autorización para revisarlo y pulse «Revisar esta página».",
                  "Opcional: pulse «Rechazar» en su banner, recargue, vuelva a pulsar el marcador y elija «Comprobar después de rechazar»."],
        "boton": "Revisión de consentimiento", "copiar": "O pegue esto en un marcador nuevo:",
        "csp": "Si la política de seguridad (CSP) de su sitio bloquea los scripts externos, el marcador no puede ejecutarse: escríbame y lo reviso con su autorización por escrito.",
        "demo_h": "Pruébelo antes en la tienda demo", "demo_p": "La misma tienda que usó PP10, en dos versiones. En esta copia publicada la CSP bloquea Google, Meta y TikTok, así que nadie es rastreado, pero las etiquetas siguen en la página y la revisión las encuentra.",
        "ir_rota": "Abrir la tienda con fallos", "ir_bien": "Abrir la tienda corregida",
        "visto": "Lo que encontró la revisión en el navegador (corrida de verificación)", "hallazgos": "hallazgos", "sin_datos": "Ejecute scripts/verify_site.py para rellenar esto.",
        "limites": "Límites: una página, un momento. No ve el etiquetado del lado del servidor, las cookies HttpOnly, lo que carga dentro de iframes ni lo que cargó antes de abrir la página. Para el cuadro completo ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) en su sitio, con su autorización.",
        "fix_h": "Qué incluye la corrección",
        "fix": ["Inventario de todas las etiquetas del sitio: qué carga, desde dónde y con qué consentimiento.",
                "Google Tag Manager con activadores de consentimiento: Google Ads, Meta, TikTok y los demás solo se disparan tras la elección correcta.",
                "Consent Mode v2: las cuatro señales (ad_storage, analytics_storage, ad_user_data, ad_personalization) denegadas por defecto y actualizadas por el clic del visitante.",
                "Su gestor de consentimiento (Cookiebot, OneTrust, CookieYes, Complianz…) con «Rechazar todo» en la primera capa, del mismo tamaño y estilo que «Aceptar todo».",
                "Señal GPC respetada y enlace «No vender ni compartir mis datos» para visitantes de EE. UU.",
                "Informe antes/después en español e inglés con el escáner de PP10, para enseñárselo a su cliente o a su abogado."],
        "ej_h": "Informes de ejemplo (de PP10, tienda demo)", "ej": [("informes/mala/informe_es.pdf", "Informe de la tienda con fallos (PDF)"), ("informes/corregida/informe_es.pdf", "Informe de la tienda corregida (PDF)"), ("informes/prospeccion/prospeccion_es.pdf", "Resumen de dos páginas (PDF)")],
        "cot_h": "Calcule el precio de su corrección", "cot_p": "Responda seis preguntas y vea el plan y el precio. No se envía nada: el botón abre un correo con sus respuestas.",
        "f": {"dominios": "¿Cuántos dominios?", "idiomas": "¿Cuántos idiomas tiene el sitio?", "etiquetas": "¿Cuántas etiquetas de marketing (Google Ads, Meta, TikTok, LinkedIn…)?",
              "consent_mode": "¿Usa Google Analytics o Google Ads?", "combo": "¿Ya es cliente de mi servicio de accesibilidad (N2) o de seguridad (N4)?", "monitoreo": "Monitoreo opcional"},
        "si": "Sí", "no": "No", "mon": {"no": "Sin monitoreo", "basico": "Básico · escaneo semanal, 1 sitio", "plus": "Plus · escaneo semanal, hasta 3 dominios, alertas"},
        "out": {"plan": "Plan", "precio": "Precio", "descuento": "Descuento por paquete", "total": "Total", "dias": "Plazo", "monitoreo": "Monitoreo"},
        "txt": {"dias": "{d} días hábiles", "mes": "{p}/mes", "sin_monitoreo": "no incluido", "a_medida": "Presupuesto a medida", "consultar": "hablemos", "asunto": "Presupuesto de corrección de consentimiento"},
        "cot_btn": "Enviarme este presupuesto",
        "price_h": "Precios", "price_n": "Precios de apertura, a validar con los primeros clientes. Monitoreo opcional: US$49–99/mes. 10 % de descuento para clientes de mis paquetes de accesibilidad (N2) o seguridad (N4). 50 % al empezar y 50 % al entregar.",
        "combo_h": "Paquetes combinados", "combo": [("Accesibilidad + consentimiento", "El paquete WCAG 2.2 AA para tiendas (N2) más esta corrección: una sola intervención en su tema, un solo informe.", N02), ("Socio de seguridad + consentimiento", "Para clientes de mi servicio mensual de seguridad (N4): la corrección con 10 % de descuento y el escaneo en el informe mensual.", N04)],
        "guias_h": "Guías de corrección por gestor de consentimiento", "guias_p": "Paso a paso, con los ajustes que reviso en cada uno. Úselas gratis, aunque lo haga usted.",
        "no_h": "Lo que no hago", "nohago": ["Asesoría legal ni de DPO: corrijo la parte técnica; lo que dice su política lo decide su abogado", "Revisar sitios sin la autorización del dueño", "Prometer cumplimiento: el informe documenta lo que vio un navegador y cuándo", "Venderle otra suscripción que no necesita: el monitoreo es opcional"],
        "faq_h": "Preguntas",
        "faq": [("Cookiebot u OneTrust ya escanean mi sitio. ¿Para qué usted?", "Sus escáneres listan cookies. No le arreglan el Google Tag Manager, la etiqueta de Meta que se dispara antes de elegir ni el Consent Mode concedido por defecto. Ese arreglo es lo que vendo, con informe antes/después."),
                ("¿Necesito Consent Mode v2?", "Si usa audiencias o medición de Google Ads con visitantes del EEE, Google exige ad_user_data y ad_personalization desde marzo de 2024. Sin ellas, sus campañas pierden datos."),
                ("¿Necesita mis contraseñas?", "No. Me da un usuario de Google Tag Manager y acceso a su CMP, con el rol mínimo, y lo quita al terminar."),
                ("¿Esto es asesoría legal?", "No. Muestro lo que ve un navegador y corrijo la configuración técnica. Lo que debe decir su política de privacidad es cosa de su abogado o DPO.")],
        "legal_terms": "Términos", "legal_privacy": "Privacidad", "contacto": "Contacto",
        "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "volver": "Volver a la página principal", "mon_mas": "Monitoreo de consentimiento: qué revisa el escaneo semanal",
    },
}


# Página propia del monitoreo (producto aparte en Creem). Solo hechos del repo: correccion/monitor.py, negocio/TERMINOS-*.md,
# negocio/CREEM-PRODUCTOS.md, PRIVACIDAD-*.md y la demo sin red (verificacion/monitor_demo.json, README).
CREEM = json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8"))
creem_url = lambda nombre: next(l["url"] for l in CREEM if l["nombre"] == nombre)  # noqa: E731
MON = {
    "en": {"path": "/consent-monitoring/", "h1": "Cookie consent monitoring: weekly scans for trackers that fire before consent",
           "intro": "A scheduled scan of your verified site that checks every week whether a marketing tracker loads before the visitor chooses, or keeps loading after “Reject”. It catches what breaks after the fix: a new plugin, a tag pasted into the theme, a change in Google Tag Manager. Monthly, no lock-in.",
           "cta": "Start Basic for US$49 a month", "o": "or", "plus": "Plus for US$99 a month", "cal": "book 15 minutes",
           "planes_h": "Plans", "planes": [("Basic · US$49/month", "Weekly scan of 1 verified site."), ("Plus · US$99/month", "Weekly scan of up to 3 domains, with alerts.")],
           "que_h": "What each scan checks", "que": [
               "A new marketing tracker loading before consent, with no interaction with the banner, with and without the browser's GPC signal.",
               "A new finding compared with the previous scan, such as Consent Mode granted by default or a hidden “Reject”.",
               "Trackers that keep loading after the visitor rejects.",
               "Findings resolved since the previous scan."],
           "como_h": "How it starts", "como": [
               "Written authorization from the site owner.",
               "You publish an ownership token on your site: a meta tag named n15-verificacion or the file /.well-known/n15-verificacion.txt. Without the token, nothing is scanned.",
               "Each scan is saved with its date in your site's history and compared with the previous one.",
               "When a new tracker appears before consent, you get an email alert."],
           "demo_h": "Tested on the PP10 demo store", "demo_p": "Offline demo with the two real scans PP10 made of its demo store: going from broken to fixed shows 7 findings resolved; going back from fixed to broken raises 6 alerts of new trackers before consent.",
           "terms_h": "Terms", "terms": ["Monthly, no lock-in: cancel by email and billing stops the following month.", "Your access and scans are kept only while monitoring lasts and are deleted at the end.", "Payment through Creem, merchant of record."],
           "no_h": "Not included", "no": ["Fixing what the scan finds: that is the fixed-price consent fix", "Server-side tagging, which a browser scan cannot see", "Scanning sites without the owner's authorization", "Legal advice or a promise of compliance"],
           "fix": "Need the fix first? Consent Mode v2 and cookie banner fix", "volver": "Consent Mode v2 and cookie banner fix"},
    "es": {"path": "/es/monitoreo-consentimiento/", "h1": "Monitoreo de consentimiento de cookies: escaneo semanal de trackers que se disparan antes de elegir",
           "intro": "Un escaneo programado de su sitio verificado que revisa cada semana si algún tracker de marketing carga antes de que el visitante elija, o sigue cargando después de «Rechazar». Detecta lo que se rompe después de la corrección: un plugin nuevo, una etiqueta pegada en el tema, un cambio en Google Tag Manager. Mensual y sin permanencia.",
           "cta": "Empezar Básico por US$49 al mes", "o": "o", "plus": "Plus por US$99 al mes", "cal": "agende 15 minutos",
           "planes_h": "Planes", "planes": [("Básico · US$49/mes", "Escaneo semanal de 1 sitio verificado."), ("Plus · US$99/mes", "Escaneo semanal de hasta 3 dominios, con alertas.")],
           "que_h": "Qué revisa cada escaneo", "que": [
               "Un tracker de marketing nuevo que carga antes del consentimiento, sin tocar el banner, con y sin la señal GPC del navegador.",
               "Un hallazgo nuevo frente al escaneo anterior, como Consent Mode concedido por defecto o un «Rechazar» escondido.",
               "Trackers que siguen cargando después de que el visitante rechaza.",
               "Hallazgos resueltos desde el escaneo anterior."],
           "como_h": "Cómo empieza", "como": [
               "Autorización por escrito del dueño del sitio.",
               "Usted publica un token de propiedad en su sitio: una etiqueta meta llamada n15-verificacion o el archivo /.well-known/n15-verificacion.txt. Sin el token no se escanea nada.",
               "Cada escaneo se guarda con su fecha en el historial de su sitio y se compara con el anterior.",
               "Cuando aparece un tracker nuevo antes del consentimiento, recibe una alerta por correo."],
           "demo_h": "Probado con la tienda demo de PP10", "demo_p": "Demo sin red con los dos escaneos reales que PP10 hizo de su tienda demo: pasar de la versión con fallos a la corregida muestra 7 hallazgos resueltos; volver de la corregida a la que falla genera 6 alertas de trackers nuevos antes del consentimiento.",
           "terms_h": "Condiciones", "terms": ["Mensual y sin permanencia: se cancela por correo y el cobro se detiene el mes siguiente.", "Sus accesos y escaneos se guardan solo mientras dura el monitoreo y se borran al terminar.", "El pago se hace con Creem, comercio registrado."],
           "no_h": "Lo que no incluye", "no": ["Corregir lo que encuentre el escaneo: eso es la corrección a precio fijo", "Etiquetado del lado del servidor, que un escaneo de navegador no ve", "Escanear sitios sin la autorización del dueño", "Asesoría legal ni promesa de cumplimiento"],
           "fix": "¿Necesita antes la corrección? Corrección de Consent Mode v2 y del banner de cookies", "volver": "Corrección de Consent Mode v2 y cookies"},
}


def monitoreo(lang: str) -> str:
    t, m, es = T[lang], MON[lang], lang == "es"
    otro = "en" if es else "es"
    ld = {"@context": "https://schema.org", "@type": "Service", "name": m["h1"], "description": m["intro"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    lista = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)  # noqa: E731
    planes = "".join(f'<div class="plan"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in m["planes"])
    return head(lang, m["h1"], m["intro"], m["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}{MON["en"]["path"]}"><link rel="alternate" hreflang="es" href="{URL}{MON["es"]["path"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{t["path"]}">{E(m["volver"])}</a><a href="{MON[otro]["path"]}" hreflang="{otro}" lang="{otro}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(m["h1"])}</h1><p>{E(m["intro"])}</p>
<p class="acciones"><a class="cta" href="{creem_url("Consent monitoring · Basic")}" rel="noopener">{E(m["cta"])}</a> <span>{m["o"]} <a href="{creem_url("Consent monitoring · Plus")}" rel="noopener">{E(m["plus"])}</a> · <a href="{CAL}">{m["cal"]}</a></span></p></div></header>
<main id="main" class="wrap">
<section id="comprar" aria-labelledby="h-planes"><h2 id="h-planes">{m["planes_h"]}</h2><div class="planes">{planes}</div></section>
<section aria-labelledby="h-que"><h2 id="h-que">{m["que_h"]}</h2><ul>{lista(m["que"])}</ul></section>
<section aria-labelledby="h-como"><h2 id="h-como">{m["como_h"]}</h2><ol class="pasos">{lista(m["como"])}</ol></section>
<section aria-labelledby="h-demo"><h2 id="h-demo">{m["demo_h"]}</h2><p class="lead">{E(m["demo_p"])}</p><p><a href="{PP10}{"/es/" if es else "/"}">PP10</a></p></section>
<section aria-labelledby="h-terms"><h2 id="h-terms">{m["terms_h"]}</h2><ul>{lista(m["terms"])}</ul><h3>{m["no_h"]}</h3><ul class="no">{lista(m["no"])}</ul>
<p><a href="{t["path"]}">{E(m["fix"])}</a></p></section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{t["contacto"]}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{LEGAL[lang]["terms"][0]}">{t["legal_terms"]}</a> · <a href="{LEGAL[lang]["privacy"][0]}">{t["legal_privacy"]}</a> · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def head(lang, title, desc, path, extra=""):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#22132f"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">{extra}"""


def linea_clic(lang: str, t: dict) -> str:
    """Cabecera con datos reales: proveedores, peticiones y cookies antes y después del clic (escenario «aceptar» de PP10)."""
    filas = []
    for v, clase in (("mala", "rota"), ("corregida", "bien")):
        scan = json.loads((ROOT / "datos" / "pp10" / v / "escaneo.json").read_text(encoding="utf-8"))
        esc = scan["escenarios"]["aceptar"]
        carriles = []
        for fase, tipo in (("antes", "temprano"), ("despues", "espera")):
            prov = A.proveedores(esc, fase)
            items = "".join(f'<li class="{tipo}">{E(p["nombre"].split(" (")[0].split(" /")[0])} · {t["req"].format(n=len(p["peticiones"]))}'
                            f'{" · " + E(", ".join(sorted(set(p["cookies"])))) if p["cookies"] else ""}</li>' for k, p in sorted(prov.items()))
            carriles.append(f'<ul class="carril" data-fase="{t[fase]}" aria-label="{t[fase]}">{items or f"""<li class="vacio">{t["nada"]}</li>"""}</ul>')
        filas.append(f'<div class="fila {clase}"><p class="quien">{t[clase]}<small>{E(scan["fecha"][:16].replace("T", " "))} · PP10</small></p>'
                     f'{carriles[0]}<span class="clic" aria-hidden="true"></span>{carriles[1]}</div>')
    ejes = f'<div class="ejes" aria-hidden="true"><span></span><span class="izq">{t["antes"]} ← {t["clic"]}</span><span></span><span>{t["clic"]} → {t["despues"]}</span></div>'
    return f'<figure class="linea"><figcaption><p class="linea-h">{t["linea_h"]}</p><p class="linea-n">{E(t["linea_n"])}</p></figcaption>{ejes}{"".join(filas)}</figure>'


def visto(lang: str, t: dict) -> str:
    p = ROOT / "verificacion" / "resultados.json"
    if not p.exists():
        return f"<p>{t['sin_datos']}</p>"
    res = json.loads(p.read_text(encoding="utf-8")).get("escaner_en_tiendas", {})
    textos = json.loads((ROOT / "correccion" / "textos.json").read_text(encoding="utf-8"))["hallazgos"]
    out = []
    for v, clase, titulo in (("mala_con_rechazo", "rota", t["rota"]), ("corregida_con_rechazo", "bien", t["bien"])):
        ids = res.get(v, {}).get("hallazgos", [])
        lista = "".join(f"<li>{E(textos[i]['titulo'][lang])}</li>" for i in ids)
        out.append(f'<div class="tarjeta {clase}"><h4>{titulo}</h4><p class="cifra">{len(ids)}</p><p>{t["hallazgos"]}</p>{f"<ul>{lista}</ul>" if lista else ""}</div>')
    return f'<h3>{t["visto"]}</h3><div class="demo-tiendas">{"".join(out)}</div>'


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    planes = "".join(f'<div class="plan"><h3>{E(p["nombre"][lang])}</h3><p class="precio"><b>US${fmt(p["precio"])}</b></p><ul>{"".join(f"<li>{E(x)}</li>" for x in p["incluye"][lang])}</ul></div>'
                     for p in C.PLANES.values())
    sino = lambda n: f'<select id="f-{n}" name="{n}" data-etiqueta="{E(t["f"][n])}"><option value="no">{t["no"]}</option><option value="si">{t["si"]}</option></select>'  # noqa: E731
    num = lambda n, v, lo, hi: f'<input id="f-{n}" name="{n}" type="number" min="{lo}" max="{hi}" value="{v}" inputmode="numeric" data-etiqueta="{E(t["f"][n])}">'  # noqa: E731
    form = (f'<label for="f-dominios">{t["f"]["dominios"]}</label>{num("dominios", 1, 1, 20)}'
            f'<label for="f-idiomas">{t["f"]["idiomas"]}</label>{num("idiomas", 1, 1, 10)}'
            f'<label for="f-etiquetas">{t["f"]["etiquetas"]}</label>{num("etiquetas", 2, 0, 30)}'
            f'<label for="f-consent_mode">{t["f"]["consent_mode"]}</label>{sino("consent_mode")}'
            f'<label for="f-combo">{t["f"]["combo"]}</label>{sino("combo")}'
            f'<label for="f-monitoreo">{t["f"]["monitoreo"]}</label><select id="f-monitoreo" name="monitoreo" data-etiqueta="{E(t["f"]["monitoreo"])}">'
            + "".join(f'<option value="{k}">{E(v)}</option>' for k, v in t["mon"].items()) + "</select>")
    salida = "".join(f'<div><dt>{t["out"][k]}</dt><dd id="q-{k}">—</dd></div>' for k in ("plan", "precio", "descuento", "total", "dias", "monitoreo"))
    datos = {"PLANES": {k: {"precio": v["precio"], "dias": v["dias"], "nombre": v["nombre"]} for k, v in C.PLANES.items()}, "MONITOREO": C.MONITOREO, "COMBO": C.COMBO, "MAX": C.MAX, "textos": t["txt"]}
    sfx = "es" if es else "en"
    guias = "".join(f'<li><b>{n}</b><a href="/docs/cmp/{k}.{sfx}.md">{"Guía" if es else "Guide"} · {n}</a></li>' for k, n in CMPS)
    combos = "".join(f'<div class="plan"><h3>{E(a)}</h3><p>{E(b)}</p><p><a href="{u}{"/es/" if es else "/"}">{"Ver el servicio" if es else "See the service"}</a></p></div>' for a, b, u in t["combo"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ej = " · ".join(f'<a href="/{f}">{E(n)}</a>' for f, n in t["ej"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"],
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}, "offers": [{"@type": "Offer", "price": p["precio"], "priceCurrency": "USD", "name": p["nombre"][lang]} for p in C.PLANES.values()]}
    tienda_q = "" if es else "?lang=en"
    legal = LEGAL[lang]
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}/consent-fix/"><link rel="alternate" hreflang="es" href="{URL}/es/correccion-consentimiento/">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#escaner">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>{linea_clic(lang, t)}</div></header>
<main id="main" class="wrap">
<section id="escaner" aria-labelledby="h-scan"><h2 id="h-scan">{t["scan_h"]}</h2><p class="lead">{E(t["scan_p"])}</p>
<ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["pasos"])}</ol>
<div class="marcador"><a class="bm" id="marcador" href="{E(marcador(lang))}">{t["boton"]}</a></div>
<p>{t["copiar"]}</p><code class="codigo" id="codigo-marcador">{E(marcador(lang))}</code>
<p class="aviso">{E(t["csp"])}</p>
<h3>{t["demo_h"]}</h3><p class="lead">{E(t["demo_p"])}</p>
<p class="acciones"><a class="cta sec" href="/tienda/mala/{tienda_q}">{t["ir_rota"]}</a><a class="cta sec" href="/tienda/corregida/{tienda_q}">{t["ir_bien"]}</a></p>
{visto(lang, t)}
<p class="limites">{E(t["limites"])}</p></section>
<section aria-labelledby="h-fix"><h2 id="h-fix">{t["fix_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["fix"])}</ol>
<p><b>{t["ej_h"]}:</b> {ej}</p></section>
<section id="cotizar" aria-labelledby="h-cot"><h2 id="h-cot">{t["cot_h"]}</h2><p class="lead">{E(t["cot_p"])}</p>
<div class="cfg"><form id="cotizador" class="form-cfg">{form}<button class="cta sec" type="submit">{t["cot_btn"]}</button></form><dl class="cfg-out" aria-live="polite">{salida}</dl></div>
<script type="application/json" id="datos-cotizador">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="planes">{planes}</div><p>{E(t["price_n"])}</p>
<p><a href="{MON[lang]["path"]}">{t["mon_mas"]}</a></p><h3>{t["combo_h"]}</h3><div class="planes">{combos}</div></section>
<section aria-labelledby="h-guias"><h2 id="h-guias">{t["guias_h"]}</h2><p class="lead">{E(t["guias_p"])}</p><ul class="guias">{guias}</ul></section>
<section aria-labelledby="h-no"><h2 id="h-no">{t["no_h"]}</h2><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["nohago"])}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{t["contacto"]}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{legal["terms"][0]}">{t["legal_terms"]}</a> · <a href="{legal["privacy"][0]}">{t["legal_privacy"]}</a> · <a href="{REPO}">GitHub</a> · <a href="{PP10}{"/es/" if es else "/"}">PP10</a></p></footer>
<script src="/cotizador.js"></script></body></html>"""


def md(texto: str) -> str:
    """Markdown mínimo para términos y privacidad: títulos, párrafos, listas, negrita y enlaces."""
    def linea(s):
        s = E(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
        return re.sub(r"\[(.+?)\]\(((?:https?://|/|mailto:)[^)]+)\)", r'<a href="\2">\1</a>', s)
    out = []
    for b in texto.strip().split("\n\n"):
        b = b.strip()
        if b.startswith("# "):
            out.append(f"<h1>{linea(b[2:])}</h1>")
        elif b.startswith("## "):
            out.append(f"<h2>{linea(b[3:])}</h2>")
        elif all(x.strip().startswith("- ") for x in b.split("\n")):
            out.append("<ul>" + "".join(f"<li>{linea(x.strip()[2:])}</li>" for x in b.split("\n")) + "</ul>")
        else:
            out.append(f"<p>{linea(b)}</p>")
    return "\n".join(out)


def legal(lang: str, clave: str) -> str:
    t = T[lang]
    ruta, f = LEGAL[lang][clave]
    otro = LEGAL["es" if lang == "en" else "en"][clave][0]
    texto = (ROOT / "negocio" / f).read_text(encoding="utf-8")
    titulo = texto.split("\n", 1)[0].lstrip("# ").strip()
    return head(lang, titulo, titulo, ruta) + f"""</head><body><a class="skip" href="#main">{t["skip"]}</a>
<main id="main" class="wrap legal"><p><a href="{otro}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></p>{md(texto)}<p><a href="{"/es/" if lang == "es" else "/"}">{t["volver"]}</a></p></main>
<footer class="wrap"><p>{t["foot"]}</p></footer></body></html>"""


def escaner_js() -> str:
    firmas = MO.firmas()
    textos = json.loads((ROOT / "correccion" / "textos.json").read_text(encoding="utf-8"))
    css = (ROOT / "web" / "escaner.css").read_text(encoding="utf-8")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S).replace("\n", "")
    partes = ["/* N15 · escáner gratuito de consentimiento (1 página). Código: " + REPO + " (MIT). Generado por scripts/build_site.py. */",
              "(function () {", '"use strict";',
              "var N15_FIRMAS = " + json.dumps(firmas, ensure_ascii=False) + ";",
              "var N15_TEXTOS = " + json.dumps(textos, ensure_ascii=False) + ";",
              "var N15_CSS = " + json.dumps(css, ensure_ascii=False) + ";",
              (ROOT / "web" / "motor.js").read_text(encoding="utf-8").replace('"use strict";\n', "", 1).replace('if (typeof module !== "undefined") module.exports = N15Motor;', ""),
              (ROOT / "web" / "escaner-ui.js").read_text(encoding="utf-8"),
              "})();"]
    return "\n".join(partes)


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    rutas_html = {"en": ("", "consent-fix"), "es": ("es", "es/correccion-consentimiento")}
    for d in ("docs/cmp", "terms", "privacy", "es/terminos", "es/privacidad", *rutas_html["en"][1:], *rutas_html["es"]):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    shutil.copytree(ROOT / "web" / "informes", SITE / "informes")
    shutil.copytree(ROOT / "tienda", SITE / "tienda")
    for f in ("site.css", "cotizador.js", "escaner.css", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    (SITE / "escaner.js").write_text(escaner_js(), encoding="utf-8")
    for k, _ in CMPS:
        for l in ("es", "en"):
            shutil.copy(ROOT / "docs" / "cmp" / f"{k}.{l}.md", SITE / "docs" / "cmp" / f"{k}.{l}.md")
    for lang, rutas in rutas_html.items():
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
        for clave in ("terms", "privacy"):
            (SITE / LEGAL[lang][clave][0].strip("/") / "index.html").write_text(legal(lang, clave), encoding="utf-8")
    for lang in ("en", "es"):
        destino = SITE / MON[lang]["path"].strip("/") / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(monitoreo(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /tienda/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    rutas = ("/consent-fix/", "/es/correccion-consentimiento/", MON["en"]["path"], MON["es"]["path"], "/terms/", "/privacy/", "/es/terminos/", "/es/privacidad/")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in rutas) + "</urlset>\n", encoding="utf-8")
    (SITE / "llms.txt").write_text(f"# N15 · Cookie banner and Consent Mode v2 fix\n\n> {T['en']['desc']}\n\n- English: {URL}/consent-fix/\n- Español: {URL}/es/correccion-consentimiento/\n- Consent monitoring: {URL}{MON['en']['path']}\n- Code: {REPO}\n- Proof (PP10 scanner): {PP10}/\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
