"""Motor del escáner gratuito (1 página, en el navegador del dueño). Misma lógica que web/motor.js, comparada en tests/.

Recibe lo que el navegador ve en la página del propio visitante (recursos cargados, etiquetas <script>/<iframe>/<img>,
cookies, entradas de Consent Mode del dataLayer, botones del banner, enlace «No vender», señal GPC) y devuelve hallazgos.
Las reglas son las del motor de PP10 (consent_check/analisis.py) adaptadas a una sola captura: el navegador del visitante
no pulsa nada; el visitante pulsa «Rechazar», recarga y hace una segunda captura si quiere comprobar el rechazo.
Firmas: consent_check/firmas.json (las mismas de PP10)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
V2 = ("ad_storage", "analytics_storage", "ad_user_data", "ad_personalization")
ORDEN = {"alta": 0, "media": 1, "baja": 2}


def firmas() -> dict:
    return json.loads((ROOT / "consent_check" / "firmas.json").read_text(encoding="utf-8"))


def _partes(url: str) -> tuple[str, str]:
    try:
        p = urlsplit(url)
        return (p.hostname or "").lower(), p.path or "/"
    except ValueError:
        return "", "/"


def _coincide(url: str, patron: str) -> bool:
    host, ruta = _partes(url)
    dom, _, pre = patron.partition("/")
    if not host or not (host == dom or host.endswith("." + dom)):
        return False
    return not pre or ruta.lstrip("/").startswith(pre)


def _glob(nombre: str, patron: str) -> bool:
    return re.fullmatch("".join(".*" if c == "*" else re.escape(c) for c in patron), nombre) is not None


def es_tercero(url: str, sitio: str) -> bool:
    h, s = _partes(url)[0], _partes(sitio)[0]
    raiz = ".".join(s.split(".")[-2:])
    return bool(h) and not (h == s or h.endswith("." + raiz) or h == raiz)


def proveedor_de_url(url: str, f: dict) -> dict | None:
    return next((p for p in f["proveedores"] if any(_coincide(url, d) for d in p["dominios"])), None)


def proveedor_de_cookie(nombre: str, f: dict) -> dict | None:
    return next((p for p in f["proveedores"] if any(_glob(nombre, c) for c in p["cookies"])), None)


def cmp_de(captura: dict, f: dict) -> str | None:
    for u in list(captura.get("recursos") or []) + list(captura.get("etiquetas") or []):
        for c in f["cmp"]:
            if any(_coincide(u, d) for d in c["dominios"]):
                return c["nombre"]
    return captura.get("cmp_dom")


def proveedores(captura: dict, f: dict) -> dict:
    out: dict = {}
    sitio = captura.get("url") or ""

    def entrada(p):
        return out.setdefault(p["id"], {"nombre": p["nombre"], "categoria": p["categoria"], "recursos": 0, "etiquetas": 0, "cookies": []})

    for campo in ("recursos", "etiquetas"):
        vistos = set()
        for u in captura.get(campo) or []:
            if u in vistos or not es_tercero(u, sitio):
                continue
            vistos.add(u)
            p = proveedor_de_url(u, f)
            if p:
                entrada(p)[campo] += 1
    for c in captura.get("cookies") or []:
        p = proveedor_de_cookie(c, f)
        if p and c not in entrada(p)["cookies"]:
            out[p["id"]]["cookies"].append(c)
    for v in out.values():
        v["cookies"].sort()
    return out


def consent_mode(captura: dict) -> dict:
    def ultimo(accion):
        vals = [e.get("valores") or {} for e in captura.get("consent") or [] if e.get("accion") == accion]
        return vals[-1] if vals else None
    default, update = ultimo("default"), ultimo("update")
    return {"default": default, "update": update,
            "faltan_v2": [k for k in V2 if default is not None and k not in default],
            "default_concedido": [k for k in V2 if default is not None and default.get(k) == "granted"]}


def _pct(x: float) -> int:
    return int(x * 100 + 0.5)


def botones_iguales(b: dict) -> dict:
    a, r = b.get("aceptar"), b.get("rechazar")
    area = min(a["area"], r["area"]) / max(a["area"], r["area"], 1)
    fuente = min(a["fuente"], r["fuente"]) / max(a["fuente"], r["fuente"], 1)
    relleno = lambda x: re.match(r"rgba\(0, 0, 0, 0\)|transparent", x.get("fondo") or "") is None  # noqa: E731
    mismo = relleno(a) == relleno(r)
    return {"iguales": area >= 0.6 and fuente >= 0.85 and mismo, "area_pct": _pct(area), "fuente_pct": _pct(fuente), "mismo_estilo": mismo}


def analizar(captura: dict, f: dict, rechazo: dict | None = None) -> dict:
    """captura: estado de la página sin tocar el banner. rechazo: estado tras pulsar «Rechazar» y recargar (opcional)."""
    prov = proveedores(captura, f)
    cm = consent_mode(captura)
    ya_eligio = cm["update"] is not None
    b = captura.get("botones") or {}
    out: list = []

    def add(clave, gravedad, evidencia):
        out.append({"id": clave, "gravedad": gravedad, "evidencia": evidencia})

    publicidad = sorted(k for k, v in prov.items() if v["categoria"] == "publicidad")
    prov_r = proveedores(rechazo, f) if rechazo else {}
    hay_publicidad = bool(publicidad) or any(v["categoria"] == "publicidad" for v in prov_r.values())
    if prov and not ya_eligio:
        add("antes", "alta", {k: {"recursos": v["recursos"], "etiquetas": v["etiquetas"], "cookies": v["cookies"]} for k, v in sorted(prov.items())})
    if not ya_eligio:
        if not b.get("aceptar") and not b.get("rechazar"):
            if prov:
                add("sin_banner", "alta", {"botones_visibles": []})
        elif not b.get("rechazar"):
            add("capa", "alta", {"botones_visibles": sorted(v["texto"] for v in b.values() if v)})
        elif b.get("aceptar"):
            ig = botones_iguales(b)
            if not ig["iguales"]:
                add("desigual", "media", {"area_pct": ig["area_pct"], "fuente_pct": ig["fuente_pct"], "mismo_estilo": ig["mismo_estilo"]})
    if "google_analytics" in prov or "google_ads" in prov or cm["default"] is not None:
        if cm["default"] is None:
            add("cm_falta", "media", {"dataLayer": "sin gtag('consent','default')"})
        else:
            if cm["faltan_v2"]:
                add("cm_v2", "media", {"faltan": cm["faltan_v2"]})
            if cm["default_concedido"]:
                add("cm_concedido", "alta", {"concedidas_por_defecto": cm["default_concedido"]})
    if rechazo is not None and prov_r:
        add("rechazo", "alta", {"proveedores": sorted(prov_r)})
    con_gpc = sorted(set(publicidad if captura.get("gpc") else []) | {k for k, v in prov_r.items() if v["categoria"] == "publicidad" and rechazo.get("gpc")})
    if con_gpc:
        add("gpc", "alta", {"publicidad_con_gpc": con_gpc})
    if hay_publicidad and not captura.get("no_vender"):
        add("no_vender", "baja", {"texto_buscado": "Do Not Sell / No vender / Your Privacy Choices"})
    out.sort(key=lambda h: ORDEN[h["gravedad"]])
    return {"proveedores": prov, "marketing": sorted(prov), "publicidad": publicidad, "consent_mode": cm, "cmp": cmp_de(captura, f),
            "ya_eligio": ya_eligio, "con_rechazo": rechazo is not None, "hallazgos": out,
            "resumen": {"alta": sum(h["gravedad"] == "alta" for h in out), "media": sum(h["gravedad"] == "media" for h in out),
                        "baja": sum(h["gravedad"] == "baja" for h in out)}}
