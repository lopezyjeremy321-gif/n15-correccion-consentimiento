# Fix guide · Cookiebot (Usercentrics)

Steps to make Cookiebot (Usercentrics), Google Tag Manager and Consent Mode v2 work together. Technical guide, not legal advice: what your privacy policy says is for your lawyer or DPO.

## Before you change anything

- Run the free check (bookmark) in a private window and save the result: that’s your “before”.
- List every tag: the ones in GTM, the ones pasted in the theme and the ones added by plugins or apps.

## 1. Install

- Recommended install: Cookiebot’s official template from the Google Tag Manager Community Template Gallery, fired on “Consent Initialization – All Pages”. If the script is also pasted in the theme, remove it so it doesn’t load twice.

## 2. Consent Mode v2 defaults

- All four signals “denied” before any Google tag: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Only the visitor’s click changes them to “granted” (via the `gtag('consent','update', …)` the CMP sends).

## 3. Non-Google tags

- Meta, TikTok, LinkedIn, Pinterest and similar tags don’t read Consent Mode: in GTM, require marketing consent (additional consent `ad_storage`, or the CMP’s consent event as the trigger).
- Remove any copy of those pixels outside GTM.

## 4. Banner

- In the banner settings, turn on the decline button on the first layer and use the same button template as for accept.

## 5. Check

- GTM preview (Tag Assistant): the consent tab shows everything “denied” on load and no marketing tag fired.
- Run the bookmark again in a private window without touching the banner: 0 marketing trackers.
- Click “Reject”, reload and run the bookmark with “Check after rejecting”: 0 trackers.
- With your authorization, I run the PP10 scanner (five scenarios, with and without GPC) and hand you the before/after report.

## Cookiebot (Usercentrics) notes

- Cookiebot can block scripts automatically; even so, the Meta and TikTok tags inside GTM need their own consent condition (step 3).
- Set the banner language to “automatic” on multi-language sites, and check that each category (preferences, statistics, marketing) has its description in every language.

Rather have me do it? Fixed price from US$600 [inference]: https://n15-correccion-consentimiento.vercel.app/#cotizar
