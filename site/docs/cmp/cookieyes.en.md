# Fix guide · CookieYes

Steps to make CookieYes, Google Tag Manager and Consent Mode v2 work together. Technical guide, not legal advice: what your privacy policy says is for your lawyer or DPO.

## Before you change anything

- Run the free check (bookmark) in a private window and save the result: that’s your “before”.
- List every tag: the ones in GTM, the ones pasted in the theme and the ones added by plugins or apps.

## 1. Install

- Recommended install: CookieYes’ template from the GTM Community Template Gallery, or the site script once in the <head>.

## 2. Consent Mode v2 defaults

- All four signals “denied” before any Google tag: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Only the visitor’s click changes them to “granted” (via the `gtag('consent','update', …)` the CMP sends).

## 3. Non-Google tags

- Meta, TikTok, LinkedIn, Pinterest and similar tags don’t read Consent Mode: in GTM, require marketing consent (additional consent `ad_storage`, or the CMP’s consent event as the trigger).
- Remove any copy of those pixels outside GTM.

## 4. Banner

- In the banner customization, show “Reject All” on the first layer with the same size and style as “Accept All”.

## 5. Check

- GTM preview (Tag Assistant): the consent tab shows everything “denied” on load and no marketing tag fired.
- Run the bookmark again in a private window without touching the banner: 0 marketing trackers.
- Click “Reject”, reload and run the bookmark with “Check after rejecting”: 0 trackers.
- With your authorization, I run the PP10 scanner (five scenarios, with and without GPC) and hand you the before/after report.

## CookieYes notes

- In CookieYes’ advanced settings, turn on Google Consent Mode (GCM) support and check that the defaults are “denied” for prior-consent regions.
- If you sell to California, turn on honoring the GPC signal if your plan includes it, and the “Do Not Sell or Share” link.

Rather have me do it? Fixed price from US$600 [inference]: https://n15-correccion-consentimiento.vercel.app/#cotizar
