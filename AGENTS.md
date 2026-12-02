# AGENTS.md · N15 Corrección de cookies y Consent Mode v2 (escáner gratis como gancho)

## Comandos (Python de `D:\ClaudeBrain\proyectos\n02-accesibilidad-ecommerce\.venv\Scripts\python.exe`; Playwright con `PLAYWRIGHT_BROWSERS_PATH=D:/ClaudeBrain/cache/ms-playwright`)
| Qué | Comando |
|---|---|
| Guías por CMP | `python scripts/guias_cmp.py` → `docs/cmp/*.md` |
| Página | `python scripts/build_site.py` → `site/` (incluye `site/escaner.js` = firmas + textos + `web/motor.js` + `web/escaner-ui.js`) |
| Verificación | `python scripts/verify_site.py` (puerto 4670, mismas cabeceras que Vercel) → `verificacion/resultados.json`, `docs/capturas/`; después vuelva a ejecutar `build_site.py` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Monitor (demo, sin red) | `python -m correccion.monitor demo` → `verificacion/monitor_demo.json` |
| Escaneo de un cliente | `python -m consent_check escanear URL --token TOKEN --nombre cliente` (exige token de propiedad publicado) |
| Desplegar | `git push` a `main` (Vercel `n15-correccion-consentimiento`, Root Directory `site`) |

Puertos: 4670–4679.

## Reglas
- La revisión gratuita corre SOLO en el navegador del dueño (marcador) y pide confirmar la autorización. Nunca se escanean sitios de terceros desde un servidor; el modo «prospectar» de PP10 se quitó.
- `consent_check/` es el motor de PP10 copiado (solo cambia `__main__.py`). `datos/pp10/` son sus escaneos reales; `tienda/` es su tienda demo con el botón del escáner.
- Lógica JS = Python: `web/motor.js` ↔ `correccion/motor.py`, `web/cotizador.js` ↔ `correccion/cotizador.py`. Cambie las dos y la prueba lo comprueba con node.
- CSP sin `unsafe-inline`: nada de `style=""` ni scripts en línea. El panel del escáner usa Shadow DOM y `adoptedStyleSheets`.
- No es asesoría legal ni de DPO; nunca prometer cumplimiento (la prueba `Textos` vigila las palabras prohibidas). Precios = [inferencia].
- Cifras de README y página solo desde `verificacion/resultados.json` y `datos/pp10/`.
