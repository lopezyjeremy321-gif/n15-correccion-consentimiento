"""Genera docs/cmp/<cmp>.<es|en>.md: guía de corrección por gestor de consentimiento (Cookiebot, OneTrust, CookieYes,
Complianz). Los pasos comunes son los mismos; cada CMP añade sus notas. Los nombres de menús cambian con las versiones:
la guía dice qué buscar, no promete la ruta exacta. Uso: python scripts/guias_cmp.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CMP = {
    "cookiebot": {
        "nombre": "Cookiebot (Usercentrics)",
        "es": ["Instalación recomendada: la plantilla oficial de Cookiebot en la galería de plantillas de la comunidad de Google Tag Manager, disparada con «Consent Initialization – All Pages». Si el script está pegado en el tema, quítelo para no cargarlo dos veces.",
               "Cookiebot puede bloquear scripts automáticamente; aun así, las etiquetas de Meta y TikTok dentro de GTM necesitan su propia condición de consentimiento (paso 3).",
               "En la configuración del banner, active el botón de rechazo en la primera capa y use la misma plantilla de botón que para aceptar.",
               "Ponga el selector de idioma del banner en «automático» si el sitio tiene varios idiomas, y revise que las categorías (preferencias, estadística, marketing) tengan su descripción en cada idioma."],
        "en": ["Recommended install: Cookiebot’s official template from the Google Tag Manager Community Template Gallery, fired on “Consent Initialization – All Pages”. If the script is also pasted in the theme, remove it so it doesn’t load twice.",
               "Cookiebot can block scripts automatically; even so, the Meta and TikTok tags inside GTM need their own consent condition (step 3).",
               "In the banner settings, turn on the decline button on the first layer and use the same button template as for accept.",
               "Set the banner language to “automatic” on multi-language sites, and check that each category (preferences, statistics, marketing) has its description in every language."]},
    "onetrust": {
        "nombre": "OneTrust",
        "es": ["Instalación recomendada: la plantilla de OneTrust para Google Tag Manager (o el script del dominio, una sola vez, lo más arriba posible del <head>).",
               "En OneTrust, la integración con Google Consent Mode se activa en la configuración del script o de la regla de geolocalización: active las cuatro señales y asigne cada una a su categoría (rendimiento → analytics_storage; publicidad dirigida → ad_storage, ad_user_data, ad_personalization).",
               "En la plantilla del banner, active «Rechazar todo» en la primera capa y dele el mismo estilo que «Aceptar todo».",
               "Revise las reglas de geolocalización: para el EEE y el Reino Unido, modelo de consentimiento previo (opt-in); para California y otros estados de EE. UU., modelo de exclusión con respeto de GPC si su versión lo ofrece."],
        "en": ["Recommended install: OneTrust’s Google Tag Manager template (or the domain script, once, as high as possible in the <head>).",
               "In OneTrust, the Google Consent Mode integration is turned on in the script or geolocation rule settings: enable all four signals and map each one to its category (performance → analytics_storage; targeting → ad_storage, ad_user_data, ad_personalization).",
               "In the banner template, enable “Reject All” on the first layer and give it the same style as “Accept All”.",
               "Check the geolocation rules: prior consent (opt-in) for the EEA and the UK; opt-out with GPC honored, if your version offers it, for California and other US states."]},
    "cookieyes": {
        "nombre": "CookieYes",
        "es": ["Instalación recomendada: la plantilla de CookieYes en la galería de plantillas de la comunidad de GTM, o el script del sitio una sola vez en el <head>.",
               "En la configuración avanzada de CookieYes, active la compatibilidad con Google Consent Mode (GCM) y compruebe que los valores por defecto quedan en «denied» para las regiones con consentimiento previo.",
               "En la personalización del banner, muestre «Rechazar todo» en la primera capa con el mismo tamaño y estilo que «Aceptar todo».",
               "Si vende a California, active la opción de respetar la señal GPC si su plan la incluye, y el enlace «Do Not Sell or Share»."],
        "en": ["Recommended install: CookieYes’ template from the GTM Community Template Gallery, or the site script once in the <head>.",
               "In CookieYes’ advanced settings, turn on Google Consent Mode (GCM) support and check that the defaults are “denied” for prior-consent regions.",
               "In the banner customization, show “Reject All” on the first layer with the same size and style as “Accept All”.",
               "If you sell to California, turn on honoring the GPC signal if your plan includes it, and the “Do Not Sell or Share” link."]},
    "complianz": {
        "nombre": "Complianz (WordPress)",
        "es": ["Complianz es un plugin de WordPress: el asistente pregunta qué estadística y qué marketing usa. Responda con lo que el escaneo encontró de verdad, no con lo que cree que tiene.",
               "Si usa Google Tag Manager, dígaselo al asistente y no pegue los píxeles en el tema ni con otro plugin: Complianz envía al dataLayer sus eventos de consentimiento, que se usan como activadores en GTM.",
               "Active la integración con Consent Mode v2 en la configuración de estadísticas/Google y compruebe en la vista previa de GTM que las cuatro señales empiezan en «denied».",
               "En el banner, deje «Denegar» visible en la primera capa con el mismo estilo que «Aceptar» (Complianz lo permite en el diseño del banner)."],
        "en": ["Complianz is a WordPress plugin: its wizard asks which statistics and marketing tools you use. Answer with what the scan actually found, not with what you think you have.",
               "If you use Google Tag Manager, tell the wizard and don’t paste pixels in the theme or through another plugin: Complianz pushes its consent events to the dataLayer, and those events are used as GTM triggers.",
               "Turn on the Consent Mode v2 integration in the statistics/Google settings and check in GTM preview that all four signals start as “denied”.",
               "In the banner, keep “Deny” visible on the first layer with the same style as “Accept” (Complianz allows it in the banner design)."]},
}
COMUN = {
    "es": {"t": "Guía de corrección · {n}", "intro": "Pasos para que {n}, Google Tag Manager y Consent Mode v2 trabajen juntos. Guía técnica, no asesoría legal: lo que debe decir su política de privacidad lo decide su abogado o DPO.",
           "h0": "Antes de tocar nada", "p0": ["Haga la revisión gratuita (marcador) en una ventana privada y guarde el resultado: es su «antes».", "Haga una lista de todas las etiquetas: las de GTM, las pegadas en el tema y las que añaden plugins o apps."],
           "h1": "1. Instalación", "h2": "2. Consent Mode v2 por defecto",
           "p2": ["Las cuatro señales en «denied» antes de cualquier etiqueta de Google: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.", "Solo el clic del visitante las cambia a «granted» (con `gtag('consent','update', …)` que envía el CMP)."],
           "h3": "3. Etiquetas que no son de Google", "p3": ["Meta, TikTok, LinkedIn, Pinterest y similares no leen Consent Mode: en GTM, exija el consentimiento de marketing (consentimiento adicional `ad_storage` o el evento de consentimiento del CMP como activador).", "Quite cualquier copia de esos píxeles fuera de GTM."],
           "h4": "4. Banner", "h5": "5. Comprobar",
           "p5": ["Vista previa de GTM (Tag Assistant): pestaña de consentimiento con todo «denied» al cargar y ninguna etiqueta de marketing disparada.", "Vuelva a pasar el marcador en una ventana privada sin tocar el banner: 0 trackers de marketing.", "Pulse «Rechazar», recargue y pase el marcador con «Comprobar después de rechazar»: 0 trackers.", "Con su autorización, ejecuto el escáner de PP10 (cinco escenarios, con y sin GPC) y le entrego el informe antes/después."],
           "notas": "Notas de {n}", "pie": "¿Prefiere que lo haga yo? Precio fijo desde US$600 [inferencia]: https://n15-correccion-consentimiento.vercel.app/es/#cotizar"},
    "en": {"t": "Fix guide · {n}", "intro": "Steps to make {n}, Google Tag Manager and Consent Mode v2 work together. Technical guide, not legal advice: what your privacy policy says is for your lawyer or DPO.",
           "h0": "Before you change anything", "p0": ["Run the free check (bookmark) in a private window and save the result: that’s your “before”.", "List every tag: the ones in GTM, the ones pasted in the theme and the ones added by plugins or apps."],
           "h1": "1. Install", "h2": "2. Consent Mode v2 defaults",
           "p2": ["All four signals “denied” before any Google tag: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.", "Only the visitor’s click changes them to “granted” (via the `gtag('consent','update', …)` the CMP sends)."],
           "h3": "3. Non-Google tags", "p3": ["Meta, TikTok, LinkedIn, Pinterest and similar tags don’t read Consent Mode: in GTM, require marketing consent (additional consent `ad_storage`, or the CMP’s consent event as the trigger).", "Remove any copy of those pixels outside GTM."],
           "h4": "4. Banner", "h5": "5. Check",
           "p5": ["GTM preview (Tag Assistant): the consent tab shows everything “denied” on load and no marketing tag fired.", "Run the bookmark again in a private window without touching the banner: 0 marketing trackers.", "Click “Reject”, reload and run the bookmark with “Check after rejecting”: 0 trackers.", "With your authorization, I run the PP10 scanner (five scenarios, with and without GPC) and hand you the before/after report."],
           "notas": "{n} notes", "pie": "Rather have me do it? Fixed price from US$600 [inference]: https://n15-correccion-consentimiento.vercel.app/#cotizar"},
}


def guia(k: str, l: str) -> str:
    c, t = CMP[k], COMUN[l]
    n = c["nombre"]
    lista = lambda xs: "\n".join(f"- {x}" for x in xs)  # noqa: E731
    return "\n\n".join([f"# {t['t'].format(n=n)}", t["intro"].format(n=n), f"## {t['h0']}", lista(t["p0"]), f"## {t['h1']}", lista(c[l][:1]),
                        f"## {t['h2']}", lista(t["p2"]), f"## {t['h3']}", lista(t["p3"]), f"## {t['h4']}", lista(c[l][2:3]),
                        f"## {t['h5']}", lista(t["p5"]), f"## {t['notas'].format(n=n)}", lista([c[l][1]] + c[l][3:]), t["pie"]]) + "\n"


if __name__ == "__main__":
    d = ROOT / "docs" / "cmp"
    d.mkdir(parents=True, exist_ok=True)
    for k in CMP:
        for l in ("es", "en"):
            (d / f"{k}.{l}.md").write_text(guia(k, l), encoding="utf-8")
    print(sorted(p.name for p in d.iterdir()))
