# Fix guide · Complianz (WordPress)

Steps to make Complianz (WordPress), Google Tag Manager and Consent Mode v2 work together. Technical guide, not legal advice: what your privacy policy says is for your lawyer or DPO.

## Before you change anything

- Run the free check (bookmark) in a private window and save the result: that’s your “before”.
- List every tag: the ones in GTM, the ones pasted in the theme and the ones added by plugins or apps.

## 1. Install

- Complianz is a WordPress plugin: its wizard asks which statistics and marketing tools you use. Answer with what the scan actually found, not with what you think you have.

## 2. Consent Mode v2 defaults

- All four signals “denied” before any Google tag: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`.
- Only the visitor’s click changes them to “granted” (via the `gtag('consent','update', …)` the CMP sends).

## 3. Non-Google tags

- Meta, TikTok, LinkedIn, Pinterest and similar tags don’t read Consent Mode: in GTM, require marketing consent (additional consent `ad_storage`, or the CMP’s consent event as the trigger).
- Remove any copy of those pixels outside GTM.

## 4. Banner

- Turn on the Consent Mode v2 integration in the statistics/Google settings and check in GTM preview that all four signals start as “denied”.

## 5. Check

- GTM preview (Tag Assistant): the consent tab shows everything “denied” on load and no marketing tag fired.
- Run the bookmark again in a private window without touching the banner: 0 marketing trackers.
- Click “Reject”, reload and run the bookmark with “Check after rejecting”: 0 trackers.
- With your authorization, I run the PP10 scanner (five scenarios, with and without GPC) and hand you the before/after report.

## Complianz (WordPress) notes

- If you use Google Tag Manager, tell the wizard and don’t paste pixels in the theme or through another plugin: Complianz pushes its consent events to the dataLayer, and those events are used as GTM triggers.
- In the banner, keep “Deny” visible on the first layer with the same style as “Accept” (Complianz allows it in the banner design).

Rather have me do it? Fixed price from US$600 [inference]: https://n15-correccion-consentimiento.vercel.app/#cotizar
