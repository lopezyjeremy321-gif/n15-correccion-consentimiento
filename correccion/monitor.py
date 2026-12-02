"""Monitoreo opcional (US$49–99/mes [inferencia]) sobre el motor de PP10: verificación de propiedad, historial y alertas.

- Propiedad: antes del primer escaneo programado, el cliente publica un token en su sitio (etiqueta <meta> o archivo
  /.well-known/n15-verificacion.txt). Sin token, no se escanea (salvo 127.0.0.1, localhost y dominios .test).
- Historial: cada escaneo (formato de consent_check.escaner) se guarda con fecha en clientes/<cliente>/<fecha>.json.
- Alertas: tracker de marketing NUEVO antes del consentimiento (sin tocar el banner, con o sin GPC), hallazgo nuevo, o
  tracker que sigue tras «rechazar». Usa consent_check.analisis (PP10) tal cual.

Uso: python -m correccion.monitor demo   → alertas sobre los escaneos reales de PP10 (rota ↔ corregida), sin red."""
from __future__ import annotations

import hashlib
import hmac
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from consent_check import analisis as A  # noqa: E402

META = "n15-verificacion"
ARCHIVO = "/.well-known/n15-verificacion.txt"
LOCALES = ("127.0.0.1", "localhost", "[::1]")


def dominio(url_o_host: str) -> str:
    h = urlsplit(url_o_host).hostname if "://" in url_o_host else url_o_host
    return (h or "").lower().removeprefix("www.")


def token_propiedad(dom: str, secreto: str) -> str:
    """Token estable por dominio (HMAC con el secreto de Jeremy, que vive fuera del repo)."""
    return "n15-" + hmac.new(secreto.encode(), dominio(dom).encode(), hashlib.sha256).hexdigest()[:32]


def es_local(url: str) -> bool:
    h = (urlsplit(url).hostname or "").lower()
    return h in ("127.0.0.1", "localhost", "::1") or h.endswith(".test") or h.endswith(".localhost")


def verificar_propiedad(token: str, html: str | None = None, txt: str | None = None) -> bool:
    """True si el HTML de la portada lleva <meta name="n15-verificacion" content="TOKEN"> o el archivo .well-known lo contiene."""
    if html:
        for m in re.finditer(r"<meta\b[^>]*>", html, re.I):
            tag = m.group(0)
            nombre = re.search(r"""name\s*=\s*["']?([^"'\s>]+)""", tag, re.I)
            valor = re.search(r"""content\s*=\s*["']?([^"'\s>]+)""", tag, re.I)
            if nombre and valor and nombre.group(1).lower() == META and hmac.compare_digest(valor.group(1), token):
                return True
    if txt:
        return any(hmac.compare_digest(linea.strip(), token) for linea in txt.splitlines() if linea.strip())
    return False


def _antes(scan: dict) -> dict[str, set]:
    return {n: set(A.proveedores(e, "antes")) for n, e in scan["escenarios"].items() if n in ("sin_interaccion", "gpc_sin_interaccion")}


def alertas(anterior: dict | None, actual: dict) -> list[dict]:
    """Alertas al comparar el escaneo actual con el anterior. Sin anterior: alerta por cada hallazgo de gravedad alta."""
    out = []
    if anterior is None:
        return [{"tipo": "hallazgo", "id": h["id"], "gravedad": h["gravedad"]} for h in A.hallazgos(actual) if h["gravedad"] == "alta"]
    pa, pb = _antes(anterior), _antes(actual)
    for esc, ahora in sorted(pb.items()):
        for prov in sorted(ahora - pa.get(esc, set())):
            out.append({"tipo": "tracker_nuevo_antes", "escenario": esc, "proveedor": prov, "gravedad": "alta"})
    d = A.diferencias(anterior, actual)
    graves = {h["id"]: h["gravedad"] for h in A.hallazgos(actual)}
    for h in d["hallazgos_nuevos"]:
        out.append({"tipo": "hallazgo_nuevo", "id": h, "gravedad": graves[h]})
    for h in d["hallazgos_resueltos"]:
        out.append({"tipo": "hallazgo_resuelto", "id": h, "gravedad": "info"})
    return out


def registrar(carpeta: Path, scan: dict) -> tuple[Path, list[dict]]:
    """Guarda el escaneo en el historial del cliente y devuelve las alertas frente al anterior."""
    carpeta.mkdir(parents=True, exist_ok=True)
    previos = sorted(carpeta.glob("*.json"))
    anterior = json.loads(previos[-1].read_text(encoding="utf-8")) if previos else None
    destino = carpeta / (scan["fecha"].replace(":", "").replace("T", "_") + ".json")
    destino.write_text(json.dumps(scan, ensure_ascii=False, indent=1), encoding="utf-8")
    return destino, alertas(anterior, scan)


def demo() -> dict:
    """Historial de demostración con los dos escaneos reales que PP10 hizo de su tienda (rota y corregida)."""
    mala = json.loads((ROOT / "datos" / "pp10" / "mala" / "escaneo.json").read_text(encoding="utf-8"))
    buena = json.loads((ROOT / "datos" / "pp10" / "corregida" / "escaneo.json").read_text(encoding="utf-8"))
    res = {"fuente": "escaneos reales de PP10 sobre su tienda demo (datos/pp10/)",
           "primer_escaneo_rota": alertas(None, mala),
           "rota_a_corregida": alertas(mala, buena),
           "corregida_a_rota_regresion": alertas(buena, mala)}
    (ROOT / "verificacion" / "monitor_demo.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


if __name__ == "__main__":
    if sys.argv[1:] == ["demo"]:
        print(json.dumps(demo(), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
