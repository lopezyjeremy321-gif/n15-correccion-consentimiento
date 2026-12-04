"""Pruebas de N15: contraste, motor del escáner JS = Python, reglas de los hallazgos, cotizador JS = Python, monitor
(propiedad y alertas sobre los escaneos reales de PP10), textos de cada hallazgo, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from correccion import cotizador as C
from correccion import monitor as M
from correccion import motor as MO

ROOT = Path(__file__).resolve().parent.parent
F = MO.firmas()
TEXTOS = json.loads((ROOT / "correccion" / "textos.json").read_text(encoding="utf-8"))["hallazgos"]


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {
    # claro
    "texto": ("#17131f", "#f6f5f9"), "texto tarjeta": ("#17131f", "#ffffff"), "apagado": ("#574f5e", "#f6f5f9"), "apagado tarjeta": ("#574f5e", "#ffffff"),
    "enlace": ("#6a3d91", "#f6f5f9"), "enlace tarjeta": ("#6a3d91", "#ffffff"), "peligro": ("#a3271a", "#ffffff"), "correcto": ("#1d6b4a", "#ffffff"),
    "botón": ("#ffffff", "#2a1838"),
    # cabecera (hallmark)
    "héroe": ("#f6eefb", "#22132f"), "héroe apagado": ("#d8c9e3", "#22132f"), "héroe pista": ("#d8c9e3", "#2f1c40"), "chip rojo": ("#22132f", "#ff8a6b"),
    "chip menta": ("#22132f", "#7fe0b5"), "línea clic": ("#ffd166", "#22132f"), "botón héroe": ("#22132f", "#7fe0b5"),
    # oscuro
    "oscuro texto": ("#f1ecf5", "#121016"), "oscuro tarjeta": ("#f1ecf5", "#1c1822"), "oscuro apagado": ("#c9bfd2", "#1c1822"), "oscuro enlace": ("#cfaef0", "#121016"),
    "oscuro enlace tarjeta": ("#cfaef0", "#1c1822"), "oscuro peligro": ("#ff9b85", "#1c1822"), "oscuro correcto": ("#8fe6bf", "#1c1822"), "oscuro botón": ("#17131f", "#cfaef0"),
    # panel del escáner (colores fijos, vive dentro del sitio del cliente)
    "panel texto": ("#17131f", "#fffdf8"), "panel apagado": ("#4d4555", "#fffdf8"), "panel enlace": ("#5b2f86", "#fffdf8"), "panel correcto": ("#1d6b4a", "#fffdf8"),
    "panel alta": ("#ffffff", "#a3271a"), "panel media": ("#ffffff", "#7a4b00"), "panel baja": ("#ffffff", "#30507a"), "panel botón": ("#ffffff", "#2a1838"),
    "panel aviso": ("#17131f", "#fff1d6"), "panel desactivado": ("#4d4555", "#e9e4ee"),
}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")

BOT_OK = {"aceptar": {"texto": "Aceptar todo", "area": 5100, "fuente": 16, "fondo": "rgb(91, 63, 140)"},
          "rechazar": {"texto": "Rechazar todo", "area": 5300, "fuente": 16, "fondo": "rgb(91, 63, 140)"},
          "config": {"texto": "Elegir", "area": 3000, "fuente": 16, "fondo": "rgba(0, 0, 0, 0)"}}
URL = "https://tienda.example/"
MALA = {"url": URL, "recursos": ["https://tienda.example/tienda.css"],
        "etiquetas": ["https://www.googletagmanager.com/gtag/js?id=G-DEMO000000", "https://connect.facebook.net/en_US/fbevents.js",
                      "https://analytics.tiktok.com/i18n/pixel/events.js?sdkid=C&lib=ttq", "https://tienda.example/marketing.js"],
        "cookies": [], "consent": [{"accion": "default", "valores": {"ad_storage": "granted", "analytics_storage": "granted"}}],
        "gpc": False, "botones": {"aceptar": {"texto": "¡Aceptar y continuar!", "area": 9000, "fuente": 16, "fondo": "rgb(91, 63, 140)"},
                                  "config": {"texto": "configurar", "area": 600, "fuente": 12, "fondo": "rgba(0, 0, 0, 0)"}},
        "no_vender": False, "cmp_dom": None}
BUENA = {"url": URL, "recursos": ["https://tienda.example/consentimiento.js"], "etiquetas": ["https://tienda.example/consentimiento.js"], "cookies": [],
         "consent": [{"accion": "default", "valores": {"ad_storage": "denied", "ad_user_data": "denied", "ad_personalization": "denied", "analytics_storage": "denied", "wait_for_update": 500}}],
         "gpc": False, "botones": BOT_OK, "no_vender": True, "cmp_dom": None}
BUENA_RECHAZO = dict(BUENA, consent=BUENA["consent"] + [{"accion": "update", "valores": {k: "denied" for k in MO.V2}}], botones={})
CASOS = [
    (MALA, None), (dict(MALA, gpc=True), None), (MALA, dict(MALA, botones={})), (BUENA, None), (dict(BUENA, gpc=True), None), (BUENA, BUENA_RECHAZO),
    ({"url": URL, "recursos": ["https://bat.bing.com/bat.js", "https://www.clarity.ms/tag/x", "https://static.hotjar.com/c/hotjar-1.js"], "etiquetas": [],
      "cookies": ["_uetsid", "_clck", "_hjSessionUser_1", "PHPSESSID"], "consent": [], "gpc": True, "botones": {}, "no_vender": False, "cmp_dom": None}, None),
    ({"url": "https://www.sitio.example/a", "recursos": ["https://cdn.sitio.example/x.js", "https://consent.cookiebot.com/uc.js", "https://region1.google-analytics.com/g/collect?v=2"],
      "etiquetas": [], "cookies": ["_ga", "_ga_ABC", "_gcl_au"], "consent": [{"accion": "default", "valores": {"ad_storage": "denied", "analytics_storage": "denied"}}],
      "gpc": False, "botones": {"aceptar": {"texto": "Allow all", "area": 8000, "fuente": 18, "fondo": "rgb(0, 0, 0)"},
                                "rechazar": {"texto": "Deny", "area": 2000, "fuente": 13, "fondo": "transparent"}}, "no_vender": True, "cmp_dom": "Cookiebot"}, None),
    ({"url": URL, "recursos": [], "etiquetas": ["not a url", "/relativa.js"], "cookies": [], "consent": [], "gpc": False, "botones": {}, "no_vender": False}, None),
    ({"url": URL, "recursos": ["https://snap.licdn.com/li.lms-analytics/insight.min.js"], "etiquetas": [], "cookies": ["li_fat_id"],
      "consent": [{"accion": "default", "valores": {}}, {"accion": "update", "valores": {"ad_storage": "granted"}}], "gpc": False,
      "botones": {"rechazar": {"texto": "Reject", "area": 3000, "fuente": 16, "fondo": "rgb(1, 2, 3)"}}, "no_vender": False}, dict(MALA, gpc=True)),
]


class Contraste(unittest.TestCase):
    def test_pares(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Motor(unittest.TestCase):
    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        js = (f"const M=require({json.dumps(str(ROOT / 'web' / 'motor.js'))});const f={json.dumps(F)};"
              f"console.log(JSON.stringify({json.dumps(CASOS)}.map(c=>M.analizar(c[0],f,c[1]))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
        self.assertEqual(out, [MO.analizar(c, F, r) for c, r in CASOS])

    def test_tienda_rota(self):
        ids = [h["id"] for h in MO.analizar(MALA, F)["hallazgos"]]
        self.assertEqual(set(ids), {"antes", "capa", "cm_concedido", "cm_v2", "no_vender"})
        self.assertEqual(MO.analizar(MALA, F)["marketing"], ["google_analytics", "meta", "tiktok"])
        con_gpc = {h["id"] for h in MO.analizar(dict(MALA, gpc=True), F)["hallazgos"]}
        self.assertIn("gpc", con_gpc)
        self.assertIn("rechazo", {h["id"] for h in MO.analizar(MALA, F, dict(MALA, botones={}))["hallazgos"]})

    def test_tienda_corregida_sin_hallazgos(self):
        for c, r in ((BUENA, None), (dict(BUENA, gpc=True), None), (BUENA, BUENA_RECHAZO)):
            self.assertEqual(MO.analizar(c, F, r)["hallazgos"], [])

    def test_botones_desiguales_y_cmp(self):
        r = MO.analizar(CASOS[7][0], F)
        self.assertEqual(r["cmp"], "Cookiebot")
        d = next(h for h in r["hallazgos"] if h["id"] == "desigual")
        self.assertEqual(d["evidencia"], {"area_pct": 25, "fuente_pct": 72, "mismo_estilo": False})
        self.assertNotIn("cdn.sitio.example", json.dumps(r["proveedores"]))   # subdominio propio: no es tercero

    def test_orden_por_gravedad(self):
        g = [h["gravedad"] for c, r in CASOS for h in MO.analizar(c, F, r)["hallazgos"]]
        self.assertTrue(g)
        for c, r in CASOS:
            orden = [MO.ORDEN[h["gravedad"]] for h in MO.analizar(c, F, r)["hallazgos"]]
            self.assertEqual(orden, sorted(orden))

    def test_cada_hallazgo_tiene_textos(self):
        ids = {h["id"] for c, r in CASOS for h in MO.analizar(c, F, r)["hallazgos"]}
        self.assertTrue(ids <= set(TEXTOS), ids - set(TEXTOS))
        for t in TEXTOS.values():
            for k in ("titulo", "arreglo"):
                self.assertTrue(t[k]["es"] and t[k]["en"])


class Cotizador(unittest.TestCase):
    CASOS = [(1, 1, 1, False, False, "no"), (1, 1, 2, False, True, "basico"), (1, 1, 3, False, False, "no"), (1, 1, 0, True, False, "plus"),
             (2, 1, 1, False, False, "no"), (1, 3, 5, True, True, "plus"), (4, 1, 1, False, False, "basico"), (1, 4, 1, False, False, "no"),
             ("", None, "x", False, False, "raro"), ("2.9", "1", "-5", False, True, "no"), (0, 0, 99, False, False, "no")]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"PLANES": C.PLANES, "MONITOREO": C.MONITOREO, "COMBO": C.COMBO, "MAX": C.MAX}
        js = (f"const Q=require({json.dumps(str(ROOT / 'web' / 'cotizador.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>Q.cotizar(c,...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [C.cotizar(*x) for x in self.CASOS])

    def test_reglas(self):
        self.assertEqual(C.cotizar()["plan"], "esencial")
        self.assertEqual(C.cotizar()["total"], 600)
        self.assertEqual(C.cotizar(consent_mode=True)["total"], 1000)
        self.assertEqual(C.cotizar(etiquetas=3)["plan"], "completa")
        self.assertEqual(C.cotizar(dominios=2)["total"], 1500)
        self.assertEqual(C.cotizar(idiomas=2, combo=True)["total"], 1350)
        self.assertEqual(C.cotizar(dominios=4)["plan"], "a_medida")
        self.assertEqual(C.cotizar(monitoreo="plus")["monitoreo_mes"], 99)
        self.assertEqual(C.desde_escaneo(MO.analizar(MALA, F)), {"etiquetas": 3, "consent_mode": True})


class Monitor(unittest.TestCase):
    def test_token_y_verificacion(self):
        t = M.token_propiedad("https://www.Tienda.example/x", "secreto-de-prueba")
        self.assertEqual(t, M.token_propiedad("tienda.example", "secreto-de-prueba"))
        self.assertNotEqual(t, M.token_propiedad("otra.example", "secreto-de-prueba"))
        self.assertTrue(M.verificar_propiedad(t, html=f'<head><meta content="{t}" name="n15-verificacion"></head>'))
        self.assertTrue(M.verificar_propiedad(t, txt=f"# n15\n{t}\n"))
        self.assertFalse(M.verificar_propiedad(t, html=f'<meta name="otra" content="{t}">'))
        self.assertFalse(M.verificar_propiedad(t, html="<meta name='n15-verificacion' content='n15-falso'>", txt="nada"))
        self.assertTrue(M.es_local("http://127.0.0.1:4670/tienda/mala/") and M.es_local("https://tienda.test/"))
        self.assertFalse(M.es_local("https://tienda.example/"))

    def test_alertas_con_escaneos_reales_de_pp10(self):
        r = M.demo()
        self.assertFalse([a for a in r["rota_a_corregida"] if a["tipo"] != "hallazgo_resuelto"])
        nuevos = {(a["escenario"], a["proveedor"]) for a in r["corregida_a_rota_regresion"] if a["tipo"] == "tracker_nuevo_antes"}
        self.assertIn(("sin_interaccion", "meta"), nuevos)
        self.assertEqual({p for e, p in nuevos if e == "sin_interaccion"}, {"google_analytics", "meta", "tiktok"})


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "correccion", "docs", "tienda"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".json", ".yml"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)

    def test_sin_estilos_ni_scripts_en_linea(self):
        for p in (ROOT / "site").rglob("*.html") if (ROOT / "site").exists() else []:
            h = p.read_text(encoding="utf-8")
            self.assertNotRegex(h, r'\sstyle="', p.name)
            self.assertNotRegex(h, r"<style", p.name)
            for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", h, re.S):
                self.assertTrue("src=" in m.group(1) or "application/json" in m.group(1) or "application/ld+json" in m.group(1), p.name)


if __name__ == "__main__":
    unittest.main()
