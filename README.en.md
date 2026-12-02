# N15 · Cookie banner and Consent Mode v2 fix (free check as the hook)

Business: a **free one-page check** the owner runs on their own site (a bookmark in their browser) shows whether Meta, Google or TikTok load before the visitor chooses; what gets paid is the **fix** (Google Tag Manager + Consent Mode v2 + a properly configured CMP), US$600–1,500 fixed price. No new subscription: monitoring is optional.

Page: https://n15-correccion-consentimiento.vercel.app/ · Spanish: https://n15-correccion-consentimiento.vercel.app/es/ · [README en español](README.md)
Technical proof: [PP10 consent checker](https://pp10-verificador-consentimiento.vercel.app/) (its engine, real scans and demo store are reused here).

> “Moda Guayacán (demo)” is a made-up store with fake IDs. **Not legal or DPO advice.** Prices are inferences pending approval.

## Measured results (`verificacion/resultados.json`)
The free check used for real in the browser, with the same headers (CSP) as Vercel:

| Run | Findings |
|---|---|
| Broken store, banner untouched | 5: trackers before choice (Google Analytics, Meta, TikTok), no “Reject” on the first layer, Consent Mode granted by default, v2 signals missing, no “Do Not Sell” |
| Broken store, after “Reject” and reload | 6 (+ trackers still present after reject) |
| Broken store, with GPC | 6 (+ GPC ignored) |
| Fixed store: untouched, after reject, with GPC | **0** |

- Browser result **identical** to `correccion/motor.py` in all 6 runs; JS engine = Python in 10 node test cases too.
- Quote tool used on the page = Python. 0 third-party responses: the CSP blocked the broken store’s 3 requests.
- axe (WCAG 2.2 AA + best practices): **0 violations** across 14 page×mode runs. 390 px mobile without horizontal scroll. 14 tests pass. **Criteria: 16/16.**
- Monitoring demo (offline, PP10’s real scans): broken→fixed = 7 findings resolved; fixed→broken = 6 new-tracker-before-consent alerts.

Commands: [AGENTS.md](AGENTS.md) (Spanish). MIT license; fonts under SIL OFL 1.1.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
