# Fix guide · OneTrust

Steps to make OneTrust, Google Tag Manager and Consent Mode v2 work together. Technical guide, not legal advice: what your privacy policy says is for your lawyer or DPO.

## Before you change anything

- Run the free check (bookmark) in a private window and save the result: that’s your “before”.
- List every tag: the ones in GTM, the ones pasted in the theme and the ones added by plugins or apps.

## 1. Install

- Recommended install: OneTrust’s Google Tag Manager template (or the domain script, once, as high as possible in the <head>).

## 2. Consent Mode v2 defaults

- All four signals “denied” before any Google tag: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Only the visitor’s click changes them to “granted” (via the `gtag('consent','update', …)` the CMP sends).

## 3. Non-Google tags

- Meta, TikTok, LinkedIn, Pinterest and similar tags don’t read Consent Mode: in GTM, require marketing consent (additional consent `ad_storage`, or the CMP’s consent event as the trigger).
- Remove any copy of those pixels outside GTM.

## 4. Banner

- In the banner template, enable “Reject All” on the first layer and give it the same style as “Accept All”.

## 5. Check

- GTM preview (Tag Assistant): the consent tab shows everything “denied” on load and no marketing tag fired.
- Run the bookmark again in a private window without touching the banner: 0 marketing trackers.
- Click “Reject”, reload and run the bookmark with “Check after rejecting”: 0 trackers.
- With your authorization, I run the PP10 scanner (five scenarios, with and without GPC) and hand you the before/after report.

## OneTrust notes

- In OneTrust, the Google Consent Mode integration is turned on in the script or geolocation rule settings: enable all four signals and map each one to its category (performance → analytics_storage; targeting → ad_storage, ad_user_data, ad_personalization).
- Check the geolocation rules: prior consent (opt-in) for the EEA and the UK; opt-out with GPC honored, if your version offers it, for California and other US states.

Rather have me do it? Fixed price from US$600 [inference]: https://n15-correccion-consentimiento.vercel.app/#cotizar
