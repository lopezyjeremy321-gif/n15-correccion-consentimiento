"""Verificación de N15 con un servidor local (puerto 5125) que aplica las MISMAS cabeceras que Vercel (web/vercel.json, con
la CSP que bloquea a Google, Meta y TikTok): axe (WCAG 2.2 AA + buenas prácticas) en EN, ES, términos, privacidad y la
tienda corregida con el panel del escáner abierto, claro y oscuro; móvil 390 px sin scroll horizontal; el escáner
gratuito usado de verdad en las dos tiendas demo (antes de elegir, después de rechazar y con GPC), comparando cada
resultado del navegador con correccion/motor.py; el cotizador usado de verdad y comparado con correccion/cotizador.py.
Salida: verificacion/sitio.json, verificacion/resultados.json y capturas en docs/capturas/."""
import functools
import json
import re
import subprocess
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from correccion import cotizador as C  # noqa: E402
from correccion import monitor as MON  # noqa: E402
from correccion import motor as MO  # noqa: E402

PUERTO = 5125
BASE = f"http://127.0.0.1:{PUERTO}"
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/consent-fix/", "/es/correccion-consentimiento/", "/terms/", "/privacy/", "/es/terminos/", "/es/privacidad/", "/consent-monitoring/", "/es/monitoreo-consentimiento/")
CABECERAS = {h["key"]: h["value"] for h in json.loads((ROOT / "web" / "vercel.json").read_text(encoding="utf-8"))["headers"][0]["headers"]}
GPC_JS = "Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', {get: () => true, configurable: true});"
F = MO.firmas()


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        for k, v in CABECERAS.items():
            self.send_header(k, v)
        super().end_headers()

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def lanzar(pg, lang="es"):
    """Lo mismo que el marcador: carga /escaner.js en la página (aquí con el botón del aviso de demo)."""
    pg.click("#n15-lanzar")
    pg.locator("#n15-escaner #ok").wait_for()
    pg.check("#n15-escaner #ok")


def correr(pg, boton="#go"):
    pg.click(f"#n15-escaner {boton}")
    pg.locator("#n15-escaner #out h3").first.wait_for()
    return pg.evaluate("window.N15Escaner")


def comparar(n):
    py = MO.analizar(n["captura"], F, n["rechazo"])
    return {"ids_navegador": [h["id"] for h in n["resultado"]["hallazgos"]], "ids_python": [h["id"] for h in py["hallazgos"]],
            "identico": py == n["resultado"], "marketing": n["resultado"]["marketing"], "cmp": n["resultado"]["cmp"],
            "gpc": n["captura"]["gpc"], "etiquetas_terceros": [u for u in n["captura"]["etiquetas"] if urlsplit(u).hostname not in ("127.0.0.1", None)]}


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    out = {"axe": {}, "movil": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores, terceros, bloqueadas = [], [], []

    def vigilar(pg, tienda=False):
        pg.on("pageerror", lambda e: errores.append(f"{pg.url} {e}"))
        pg.on("console", lambda m: errores.append(f"{pg.url} {m.text}") if m.type == "error" and not (tienda and "Content Security Policy" in m.text) else None)
        ext = lambda u: urlsplit(u).hostname not in ("127.0.0.1",) and not u.startswith("data:")  # noqa: E731
        pg.on("response", lambda r: terceros.append(r.url) if ext(r.url) else None)   # respuestas reales de terceros
        pg.on("requestfailed", lambda r: bloqueadas.append(f"{r.url} · {r.failure}") if ext(r.url) else None)

    escaner = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        # 1 · axe en las páginas, claro y oscuro
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            vigilar(pg)
            for path in PAGINAS:
                pg.goto(BASE + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(BASE + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.goto(BASE + PAGINAS[0])
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()

        # 2 · el escáner gratuito, de verdad, en la tienda con fallos: antes de elegir y después de rechazar
        ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="es-ES")
        pg = ctx.new_page()
        vigilar(pg, tienda=True)
        pg.goto(BASE + "/tienda/mala/")
        time.sleep(1.0)
        lanzar(pg)
        escaner["mala_antes"] = comparar(correr(pg))
        pg.screenshot(path=str(shots / "escaner-tienda-mala.png"))
        pg.click("#n15-escaner #x")
        pg.click("#b-config")
        pg.click("#b-rechazar")
        pg.reload()
        time.sleep(1.0)
        lanzar(pg)
        escaner["mala_con_rechazo"] = comparar(correr(pg, "#go2"))
        pg.screenshot(path=str(shots / "escaner-tienda-mala-rechazo.png"))
        ctx.close()

        # 3 · la tienda corregida: antes de elegir, después de rechazar; axe con el panel abierto
        for scheme in ("light", "dark"):
            ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="es-ES", color_scheme=scheme)
            pg = ctx.new_page()
            vigilar(pg, tienda=True)
            pg.goto(BASE + "/tienda/corregida/")
            time.sleep(1.0)
            lanzar(pg)
            r = comparar(correr(pg))
            v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
            out["axe"][f"/tienda/corregida/ + panel {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            if scheme == "light":
                escaner["corregida_antes"] = r
                pg.screenshot(path=str(shots / "escaner-tienda-corregida.png"))
                pg.click("#n15-escaner #x")
                pg.click("#b-rechazar")
                pg.reload()
                time.sleep(1.0)
                lanzar(pg)
                escaner["corregida_con_rechazo"] = comparar(correr(pg, "#go2"))
            ctx.close()

        # 4 · con la señal GPC del navegador
        for v in ("mala", "corregida"):
            ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="es-ES", extra_http_headers={"Sec-GPC": "1"})
            ctx.add_init_script(GPC_JS)
            pg = ctx.new_page()
            vigilar(pg, tienda=True)
            pg.goto(BASE + f"/tienda/{v}/")
            time.sleep(1.0)
            lanzar(pg)
            escaner[f"{v}_gpc"] = comparar(correr(pg))
            ctx.close()

        # 5 · el cotizador, usado de verdad
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        vigilar(pg)
        pg.goto(BASE + PAGINAS[1])
        inicial = {k: pg.inner_text(f"#q-{k}") for k in ("plan", "precio", "descuento", "total", "dias", "monitoreo")}
        pg.fill("#f-idiomas", "2")
        pg.fill("#f-etiquetas", "4")
        pg.select_option("#f-consent_mode", "si")
        pg.select_option("#f-combo", "si")
        pg.select_option("#f-monitoreo", "basico")
        final = {k: pg.inner_text(f"#q-{k}") for k in ("plan", "precio", "descuento", "total", "dias", "monitoreo")}
        esperado = C.cotizar(dominios=1, idiomas=2, etiquetas=4, consent_mode=True, combo=True, monitoreo="basico")
        pg.fill("#f-dominios", "5")
        a_medida = pg.inner_text("#q-plan")
        pg.fill("#f-dominios", "1")
        pg.locator("#cotizar").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "cotizador.png"))
        href = pg.get_attribute("#marcador", "href")
        archivos = {}
        for f in ["/docs/cmp/" + f"{k}.{l}.md" for k in ("cookiebot", "onetrust", "cookieyes", "complianz") for l in ("es", "en")] + \
                 ["/informes/mala/informe_es.pdf", "/informes/corregida/informe_en.pdf", "/escaner.js", "/escaner.css", "/llms.txt"]:
            r = pg.request.get(BASE + f)
            archivos[f] = r.status == 200 and len(r.body()) > 300
        csp = pg.request.get(BASE + "/").headers.get("content-security-policy", "")
        ctx.close()

        # 6 · móvil 390 px
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        vigilar(pg, tienda=True)
        for path in PAGINAS + ("/tienda/mala/", "/tienda/corregida/"):
            pg.goto(BASE + path)
            out["movil"][path] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(BASE + "/tienda/mala/")
        lanzar(pg)
        correr(pg)
        out["movil"]["panel del escáner"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.screenshot(path=str(shots / "movil-escaner.png"))
        pg.goto(BASE + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()

    out.update({"escaner": escaner, "cotizador": {"inicial": inicial, "final": final, "esperado": esperado, "a_medida": a_medida},
                "archivos": archivos, "errores_js": errores, "respuestas_de_terceros": sorted(set(terceros)), "bloqueadas_por_el_navegador": sorted(set(bloqueadas)), "csp": csp})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    mon = MON.demo()
    num = lambda s: int(re.sub(r"\D", "", s) or 0)  # noqa: E731
    ids = lambda k: set(escaner[k]["ids_navegador"])  # noqa: E731
    res = {"fecha": time.strftime("%Y-%m-%d"),
           "escaner_en_tiendas": {k: {"hallazgos": v["ids_navegador"], "marketing": v["marketing"], "igual_que_python": v["identico"], "gpc": v["gpc"]} for k, v in escaner.items()},
           "cotizador_caso": {"pedido": "1 dominio, 2 idiomas, 4 etiquetas, Google, cliente de N2/N4, monitoreo básico", "pagina": final, "python": esperado},
           "monitor_demo": {"rota_a_corregida_resueltos": len(mon["rota_a_corregida"]), "regresion_trackers_nuevos": sum(a["tipo"] == "tracker_nuevo_antes" for a in mon["corregida_a_rota_regresion"])},
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "respuestas_de_terceros": len(set(terceros)), "intentos_bloqueados_por_csp": sorted({b.split(" · ")[0] for b in bloqueadas}), "movil_sin_scroll_horizontal": all(out["movil"].values()),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "escaner_navegador_igual_que_python_en_todos_los_casos": all(v["identico"] for v in escaner.values()),
        "mala_detecta_los_3_pixeles_antes_de_elegir": escaner["mala_antes"]["marketing"] == ["google_analytics", "meta", "tiktok"] and "antes" in ids("mala_antes"),
        "mala_detecta_rechazar_escondido_y_consent_mode_concedido": {"capa", "cm_concedido", "cm_v2"} <= ids("mala_antes"),
        "mala_detecta_que_rechazar_no_apaga_nada": "rechazo" in ids("mala_con_rechazo"),
        "mala_detecta_gpc_ignorado": "gpc" in ids("mala_gpc"),
        "corregida_0_hallazgos_antes_rechazo_y_gpc": not (ids("corregida_antes") | ids("corregida_con_rechazo") | ids("corregida_gpc")),
        "cotizador_igual_que_python": final["plan"] == C.PLANES[esperado["plan"]]["nombre"]["es"] and num(final["total"]) == esperado["total"] and num(final["descuento"]) == esperado["descuento"],
        "cotizador_a_medida_con_5_dominios": a_medida == "Presupuesto a medida",
        "marcador_carga_escaner_del_sitio": href.startswith("javascript:") and "/escaner.js?lang=es" in href,
        "csp_igual_que_vercel_y_0_respuestas_de_terceros": "script-src 'self'" in csp and not terceros,
        "documentos_servidos": all(archivos.values()),
        "monitor_alerta_regresion_con_datos_de_pp10": res["monitor_demo"]["regresion_trackers_nuevos"] >= 3,
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in out["axe"].items() if v}, ensure_ascii=False))
    print(errores[:10], sorted(set(terceros))[:10], sorted(set(bloqueadas))[:5])


if __name__ == "__main__":
    main()
