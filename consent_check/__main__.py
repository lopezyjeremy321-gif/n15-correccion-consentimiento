"""consent-check (motor de PP10, copiado sin cambios salvo este archivo) · uso:
  python -m consent_check escanear URL --token TOKEN [--nombre cliente]   → clientes/<nombre>/<fecha>/ (JSON, PDF ES/EN, alertas, diferencias)
Solo sitios de clientes que publicaron su token de verificación (correccion/monitor.py), o 127.0.0.1/localhost/.test.
En N15 se quitó el modo «prospectar» de PP10: nunca se escanean sitios de terceros sin la autorización del dueño.
Pasivo: visita como un visitante, solo pulsa los botones del banner y no envía formularios."""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

from . import analisis as A
from . import escaner as S
from . import informe as I

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from correccion import monitor as M  # noqa: E402

INFORMES = ROOT / "clientes"


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "sitio"


def _leer(url: str) -> str | None:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "n15-verificacion"}), timeout=15) as r:
            return r.read(300_000).decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return None


def propiedad_ok(url: str, token: str | None) -> bool:
    if M.es_local(url):
        return True
    if not token:
        return False
    p = urlsplit(url)
    raiz = f"{p.scheme}://{p.netloc}"
    return M.verificar_propiedad(token, html=_leer(raiz + "/"), txt=_leer(raiz + M.ARCHIVO))


def escanear(url: str, nombre: str | None, token: str | None) -> Path:
    if not propiedad_ok(url, token):
        raise SystemExit("Sin verificación de propiedad: el cliente debe publicar su token (meta n15-verificacion o /.well-known/n15-verificacion.txt).")
    nombre = _slug(nombre or urlsplit(url).hostname or "sitio")
    carpeta = INFORMES / nombre / time.strftime("%Y-%m-%d_%H%M")
    scan = S.escanear(url, capturas=carpeta)
    (carpeta / "escaneo.json").write_text(json.dumps(scan, ensure_ascii=False, indent=1), encoding="utf-8")
    previos = sorted(p for p in (INFORMES / nombre).glob("*/escaneo.json") if p.parent != carpeta)
    anterior = json.loads(previos[-1].read_text(encoding="utf-8")) if previos else None
    (carpeta / "alertas.json").write_text(json.dumps(M.alertas(anterior, scan), ensure_ascii=False, indent=1), encoding="utf-8")
    if anterior:
        (carpeta / "diferencias.json").write_text(json.dumps(A.diferencias(anterior, scan), ensure_ascii=False, indent=1), encoding="utf-8")
    for lang in ("es", "en"):
        I.pdf(I.html_informe(scan, lang, carpeta / "banner.png"), carpeta / f"informe_{lang}.pdf")
    return carpeta


def main():
    ap = argparse.ArgumentParser(prog="consent_check")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("escanear")
    e.add_argument("url")
    e.add_argument("--nombre")
    e.add_argument("--token")
    a = ap.parse_args()
    print(escanear(a.url, a.nombre, a.token))


if __name__ == "__main__":
    main()
