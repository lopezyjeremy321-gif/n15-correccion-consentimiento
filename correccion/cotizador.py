"""Cotizador de la corrección (GTM + Consent Mode v2 + CMP). Misma lógica que web/cotizador.js (comparada en tests/).
Todos los precios son [inferencia] del prompt N15 y de la lista auditada: Jeremy debe aprobarlos."""
from __future__ import annotations

PLANES = {
    "esencial": {"precio": 600, "dias": 3, "nombre": {"es": "Esencial", "en": "Essential"},
                 "incluye": {"es": ["1 sitio, 1 gestor de consentimiento (CMP)", "Hasta 2 etiquetas de marketing", "Rechazar en la primera capa y GPC", "Nuevo escaneo de comprobación"],
                             "en": ["1 site, 1 consent manager (CMP)", "Up to 2 marketing tags", "Reject on the first layer and GPC", "Re-scan to confirm"]}},
    "completa": {"precio": 1000, "dias": 5, "nombre": {"es": "Completa", "en": "Complete"},
                 "incluye": {"es": ["Todo lo de Esencial", "Google Tag Manager con activadores de consentimiento", "Consent Mode v2 (las 4 señales)", "Varias etiquetas (Google Ads, Meta, TikTok…)"],
                             "en": ["Everything in Essential", "Google Tag Manager with consent triggers", "Consent Mode v2 (all 4 signals)", "Several tags (Google Ads, Meta, TikTok…)"]}},
    "multi": {"precio": 1500, "dias": 8, "nombre": {"es": "Varios dominios o idiomas", "en": "Multi-domain or multi-language"},
              "incluye": {"es": ["Todo lo de Completa", "Hasta 3 dominios o 3 idiomas", "Banner y textos en cada idioma", "Un escaneo por dominio"],
                          "en": ["Everything in Complete", "Up to 3 domains or 3 languages", "Banner and copy in each language", "One scan per domain"]}},
}
MONITOREO = {"no": 0, "basico": 49, "plus": 99}   # US$/mes, opcional
COMBO = 0.10   # descuento si ya paga N2 (accesibilidad) o N4 (socio de seguridad)
MAX = {"dominios": 3, "idiomas": 3}


def _entero(x, lo, hi, defecto):
    try:
        n = int(float(x))
    except (TypeError, ValueError, OverflowError):
        n = defecto
    return max(lo, min(hi, n))


def cotizar(dominios=1, idiomas=1, etiquetas=1, consent_mode=False, combo=False, monitoreo="no") -> dict:
    d, i, e = _entero(dominios, 1, 20, 1), _entero(idiomas, 1, 10, 1), _entero(etiquetas, 0, 30, 1)
    mon = MONITOREO.get(monitoreo, 0)
    if d > MAX["dominios"] or i > MAX["idiomas"]:
        return {"plan": "a_medida", "precio": None, "descuento": 0, "total": None, "dias": None, "monitoreo_mes": mon}
    plan = "multi" if d > 1 or i > 1 else "completa" if consent_mode or e > 2 else "esencial"
    precio = PLANES[plan]["precio"]
    desc = int(precio * COMBO + 0.5) if combo else 0
    return {"plan": plan, "precio": precio, "descuento": desc, "total": precio - desc, "dias": PLANES[plan]["dias"], "monitoreo_mes": mon}


def desde_escaneo(resultado: dict) -> dict:
    """Respuestas sugeridas a partir del resultado del escáner (lo usa el enlace «calcular el precio» del panel)."""
    google = any(k in resultado["marketing"] for k in ("google_analytics", "google_ads"))
    return {"etiquetas": len(resultado["marketing"]), "consent_mode": google or resultado["consent_mode"]["default"] is not None}
