---
title: "Consent Mode v2 and cookie banner fix | Jeiperd"
description: "Free check: do Meta, Google or TikTok pixels fire before visitors choose? I fix Google Tag Manager, Consent Mode v2 and your CMP. Book a 15-min call."
url: "https://n15-correccion-consentimiento.vercel.app/consent-fix/"
lang: "en"
updated: "2026-12-04"
---

## Free check of one page of YOUR site

A bookmark that runs in your browser, on the page you have open. It reads what already loaded (tracker scripts and requests, cookies, the Consent Mode settings in the dataLayer, the banner buttons, the “Do Not Sell” link, your browser’s GPC signal). It clicks nothing, and nothing is sent to me.

- Drag the button below to your bookmarks bar (or create a bookmark and paste the code).
- Open a page of your own site in a private window. Don’t touch the cookie banner.
- Click the bookmark, confirm you own the site or are authorized to check it, and press “Check this page”.
- Optional: click “Reject” in your banner, reload, click the bookmark again and press “Check after rejecting”.

Consent check

Or paste this into a new bookmark:
`javascript:(function(){var s=document.createElement('script');s.src='https://n15-correccion-consentimiento.vercel.app/escaner.js?lang=en&t='+Date.now();document.body.appendChild(s);})();`

If your site’s security policy (CSP) blocks external scripts, the bookmark can’t run: write to me and I’ll check it with your written authorization.

### Try it first on the demo store

The same store PP10 used, in two versions. In this published copy the CSP blocks Google, Meta and TikTok, so nobody is tracked, but the tags are still in the page and the check finds them.

[Open the broken store](https://n15-correccion-consentimiento.vercel.app/tienda/mala/?lang=en)[Open the fixed store](https://n15-correccion-consentimiento.vercel.app/tienda/corregida/?lang=en)

### What the checker found in the browser (verification run)

#### Broken store

6

findings

- Marketing trackers before any choice
- No “Reject” on the banner’s first layer
- Consent Mode grants by default
- Trackers still present after “reject”
- Consent Mode incomplete: v2 signals missing
- No “Do Not Sell or Share” link

#### Fixed store

0

findings

Limits: one page, one moment. It can’t see server-side tagging, HttpOnly cookies, what loads inside iframes, or what loaded before you opened the page. For the full picture I run the PP10 scanner (five scenarios, with and without GPC) on your site with your authorization.

## What the fix includes

- Inventory of every tag on the site: what loads, from where, and under which consent.
- Google Tag Manager with consent triggers: Google Ads, Meta, TikTok and the rest only fire after the right choice.
- Consent Mode v2: all four signals (ad_storage, analytics_storage, ad_user_data, ad_personalization) denied by default and updated by the visitor’s click.
- Your consent manager (Cookiebot, OneTrust, CookieYes, Complianz…) with “Reject all” on the first layer, same size and style as “Accept all”.
- GPC signal honored and a “Do Not Sell or Share” link for US visitors.
- Before/after report in English and Spanish from the PP10 scanner, so you can show it to your client or your lawyer.

**Sample reports (from PP10, demo store):** [Broken store report (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/mala/informe_en.pdf) · [Fixed store report (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/corregida/informe_en.pdf) · [Two-page summary (PDF)](https://n15-correccion-consentimiento.vercel.app/informes/prospeccion/prospeccion_en.pdf)

## Price your fix

Answer six questions to see the plan and the price. Nothing is sent: the button opens an email with your answers.

Plan—

Price—

Bundle discount—

Total—

Timeline—

Monitoring—

## Prices

### Essential

**US$600**

- 1 site, 1 consent manager (CMP)
- Up to 2 marketing tags
- Reject on the first layer and GPC
- Re-scan to confirm

### Complete

**US$1,000**

- Everything in Essential
- Google Tag Manager with consent triggers
- Consent Mode v2 (all 4 signals)
- Several tags (Google Ads, Meta, TikTok…)

### Multi-domain or multi-language

**US$1,500**

- Everything in Complete
- Up to 3 domains or 3 languages
- Banner and copy in each language
- One scan per domain

Opening prices, to be validated with the first clients. Optional monitoring: US$49–99/month. 10% off for clients of my accessibility (N2) or security (N4) packages. 50% to start, 50% on delivery.

[Consent monitoring: what the weekly scan checks](https://n15-correccion-consentimiento.vercel.app/consent-monitoring/)

### Bundles

### Accessibility + consent

The WCAG 2.2 AA store package (N2) plus this fix: one visit to your theme, one report.

[See the service](https://n02-accesibilidad-ecommerce.vercel.app/)

### Security partner + consent

For clients of my monthly security service (N4): the fix with 10% off and the scan in the monthly report.

[See the service](https://n04-socio-seguridad-operativa.vercel.app/)

## Fix guides by consent manager

Step by step, with the settings I check in each one. Free to use, even if you do it yourself.

- **Cookiebot**[Guide · Cookiebot](https://n15-correccion-consentimiento.vercel.app/docs/cmp/cookiebot.en.md)
- **OneTrust**[Guide · OneTrust](https://n15-correccion-consentimiento.vercel.app/docs/cmp/onetrust.en.md)
- **CookieYes**[Guide · CookieYes](https://n15-correccion-consentimiento.vercel.app/docs/cmp/cookieyes.en.md)
- **Complianz**[Guide · Complianz](https://n15-correccion-consentimiento.vercel.app/docs/cmp/complianz.en.md)

## What I don’t do

- Legal advice or DPO services: I fix the technical part; your lawyer decides what your policy says
- Check sites without the owner’s authorization
- Promise compliance: the report documents what a browser saw, and when
- Sell you another subscription you don’t need: monitoring is optional

## Questions

### Cookiebot or OneTrust already scan my site. Why you?

Their scanners list cookies. They don’t fix your Google Tag Manager, your Meta tag firing before the choice or a Consent Mode granted by default. That fix is what I sell, with a before/after report.

### Do I need Consent Mode v2?

If you use Google Ads audiences or measurement with visitors from the EEA, Google requires ad_user_data and ad_personalization since March 2024. Without them, your campaigns lose data.

### Do you need my passwords?

No. You give me a Google Tag Manager user and access to your CMP, with the minimum role, and remove it when we finish.

### Is this legal advice?

No. I show what a browser sees and fix the technical setup. What your privacy policy should say is for your lawyer or DPO.

### How much does it cost to fix Meta and Google pixels that fire before cookie consent?

Essential is US$600 for 1 site, 1 consent manager and up to 2 marketing tags; Complete is US$1,000 and multi-domain or multi-language is US$1,500. It is a fixed price, 50% to start and 50% on delivery, at opening prices.

### Can I check for free whether my site loads trackers before the visitor accepts cookies?

Yes. A bookmark runs in your browser on the page you have open and reads the trackers, cookies, Consent Mode settings, banner buttons, Do Not Sell link and GPC signal; it clicks nothing and sends nothing. It covers one page at one moment.

### Does the consent fix work with Cookiebot, OneTrust, CookieYes or Complianz?

Yes. Your existing consent manager is set up with Reject all on the first layer, the same size and style as Accept all, and there are free step-by-step guides for each of the four.

### What does a Consent Mode v2 and Google Tag Manager fix include?

All four signals (ad_storage, analytics_storage, ad_user_data, ad_personalization) denied by default and updated by the visitor's click, plus consent triggers so Google Ads, Meta and TikTok fire only after the right choice. It is part of the US$1,000 Complete plan.

### What report do I get after the cookie consent fix, and can I show it to my lawyer?

You get a before/after report in English and Spanish from the PP10 scanner to show your client or your lawyer. It documents what a browser saw and when; it does not promise compliance and is not legal advice.

### Do I need a monthly subscription to keep cookie consent working after the fix?

No, monitoring is optional and costs US$49-99 a month: Basic is a weekly scan of 1 site, Plus a weekly scan of up to 3 domains with alerts.

### How long does a cookie consent and Consent Mode fix take for a single website?

The quote tool estimates 3 business days for Essential, 5 for Complete and 8 for multi-domain or multi-language. The exact timeline is agreed in writing before work starts.

### Why does using Google Analytics or Google Ads move my quote to the Complete plan?

Because Google tags need Consent Mode v2 with all four signals denied by default, and that setup is part of Complete at US$1,000. A single site with up to 2 non-Google marketing tags fits Essential at US$600.

### What if my company has more than three domains or more than three site languages?

Then the quote tool shows a custom plan instead of a price. The multi-domain or multi-language plan covers up to 3 domains or 3 languages; anything larger is quoted separately.

### Is there a discount on the consent fix if I already pay for your accessibility or security service?

Yes, clients of the accessibility package (N2) or the monthly security service (N4) get 10% off the fix. The quote tool applies it when you answer that question.

### How does the 50% deposit for the consent fix work at checkout?

Items marked 50% deposit are paid twice through Creem: once when we start and once on delivery of the before/after report, using the same payment link.

### Will I get a proper invoice with tax handled when I pay for the consent fix?

Yes. Checkout runs on Creem, which acts as merchant of record and handles tax and invoices. Prices are in US dollars.

### Can I cancel consent monitoring whenever I want?

Yes, monitoring is monthly with no lock-in. You cancel by email and billing stops the following month.

### What does the optional consent monitoring actually check each week?

A scheduled scan of your verified site that compares results over time and sends an email alert when a new tracker appears before consent. Basic covers 1 site; Plus covers up to 3 domains.

### How do you confirm I own the domain before scanning or monitoring it?

You give written authorization and publish a verification token on the domain, as a meta tag or a small file under /.well-known. Scans of client sites only happen after both steps.

### What happens to my Google Tag Manager and CMP access once the fix is delivered?

You remove the access and the removal is confirmed in writing as part of delivery. Reports and access are not published or shared, and are deleted at the end unless you sign up for monitoring.

### What is not included in the fixed-price consent fix?

Legal or DPO advice, writing your privacy policy, server-side tagging (quoted separately) and any changes you, your vendors or your plugins make after delivery.

### Can you fix consent on a server-side Google Tag Manager container?

Server-side tagging is outside the fixed-price scope and is quoted separately. The free bookmark can't see server-side tags either, so it needs a separate review.

### Why does my Meta pixel keep firing after the visitor clicks Reject?

Usually because a copy of the pixel is pasted in the theme or added by a plugin or app outside Google Tag Manager, or because the GTM tag has no consent condition. The fix moves every tag into GTM and removes the copies.

### Do Meta, TikTok and LinkedIn tags read Google Consent Mode on their own?

No. Consent Mode is read by Google tags; Meta, TikTok, LinkedIn, Pinterest and similar tags need their own marketing consent condition in Google Tag Manager, or they fire anyway.

### What is the difference between Consent Mode basic and advanced?

In basic mode Google tags don't load until the visitor consents. In advanced mode they load with the denied state and send limited cookieless pings. Which one suits your site is a decision to make with whoever handles your privacy policy.

### What do ad_storage, analytics_storage, ad_user_data and ad_personalization each control?

ad_storage covers advertising cookies, analytics_storage analytics cookies, ad_user_data whether user data is sent to Google for ads, and ad_personalization whether it can be used for personalized ads and remarketing.

### What is the Global Privacy Control signal and does the fix make my site respect it?

GPC is a browser setting that tells sites the visitor opts out of the sale or sharing of their data. The fix sets your site to honor it; whether a specific law requires that for you is a question for your lawyer.

### Who sees the Do Not Sell or Share link that the fix adds?

It is set up for US visitors. The free check only flags its absence when the page loads advertising tags.

### Why should Reject all be on the first layer and look the same as Accept all?

European data protection authorities have said refusing should be as easy as accepting, so a hidden or smaller Reject is a common problem. The fix puts both buttons on the first layer with the same size and style; this is not legal advice.

### Why does the free check ask me to use a private browser window?

Because if the page already stored a cookie choice, it no longer shows what loads before the visitor decides. A private window shows the first-visit state, which is what the check needs.

### How can I test that clicking Reject really stops the trackers on my site?

Click Reject in your banner, reload the page, run the bookmark again and press Check after rejecting. The first capture is kept in your own site's session storage so the two can be compared.

### What if my website's security policy blocks the free consent bookmark?

If your CSP blocks external scripts the bookmark can't run. Write to me and I'll check the site with your written authorization instead.

### What is the PP10 scanner and how is it different from the free bookmark?

PP10 is the full scanner I run on your site with your authorization: five scenarios, with and without GPC, and PDF reports in English and Spanish. The bookmark only sees one page at one moment.

### Can I see a sample consent report before I pay for anything?

Yes, the page links three sample PDFs made by PP10 on the demo store: the broken store report, the fixed store report and a two-page summary.

### Is the store shown in the before and after demo a real client?

No. Moda Guayacán is a made-up demo store with fake IDs, and in the published copy the CSP blocks Google, Meta and TikTok so nobody is tracked.

### What problems did the checker find on the broken demo store?

Six findings: marketing trackers before any choice, no Reject on the first layer, Consent Mode granted by default, trackers still present after reject, missing v2 signals and no Do Not Sell or Share link. The fixed store had zero.

### Can I fix my cookie banner myself with your free guides instead of hiring you?

Yes, the Cookiebot, OneTrust, CookieYes and Complianz guides are free to use. They cover the tag inventory, Consent Mode defaults, conditions for non-Google tags, the banner and how to check the result.

### Why do Google Analytics cookies appear before the visitor clicks anything on my site?

Usually Consent Mode defaults to granted, or a gtag snippet in the theme loads before the consent manager. The fix sets all four signals to denied before any Google tag and lets only the visitor's click change them.

### Will my Google Ads and analytics numbers drop after the consent fix?

Some numbers can drop, because visitors who reject are no longer tracked with cookies; that is the purpose of the fix. Sending the v2 signals correctly is what lets Google use the data of visitors who do consent.

### Do you write or update my cookie policy and privacy policy text?

No. The policy text, the legal basis for each use of data and compliance decisions belong to you and your legal adviser; I fix the technical setup.

### I run an agency: can you fix consent tracking on a client's website?

Yes, with the site owner's written authorization, and the before/after report in English and Spanish is made to be shown to your client. I don't check sites without the owner's permission.

### What happens if a plugin adds a new tracking pixel after the fix is delivered?

Changes made after delivery by you, your vendors or your plugins are outside the fix. Optional monitoring sends an email alert when a new tracker appears before consent.

### Are you liable if my site gets a privacy fine after the consent fix?

No. The draft terms exclude fines, penalties and lost campaign performance, and cap total liability at what you paid in the previous 12 months. The report documents what a browser saw; it is not a compliance promise.

### Where are you based and in which languages do you work?

I'm Jeremy López of Jeiperd Solutions in the Dominican Republic (UTC-4), and I work in English and Spanish. Reports come in both languages.

### How do I get an exact price for fixing my site's consent setup?

Answer the six questions in the quote tool on the page; it shows plan, price, discount and timeline, and its button opens an email with your answers. You can also book a 15-minute call.

### What does Re-scan to confirm mean in the Essential plan?

After the fix I scan the site again so the after result shows whether trackers still load before the choice. That after scan is compared with the before scan in the report.

### What files do I receive when the consent fix is finished?

The after scan, an alerts file and a differences file listing resolved findings, the PDF reports in English and Spanish, and written confirmation that my access was removed.

### Does the Complete plan handle TikTok, LinkedIn and Google Ads tags together?

Yes, Complete covers several marketing tags such as Google Ads, Meta and TikTok, each set in Google Tag Manager to fire only after the right consent choice.

### What does the multi-language plan add for a site in English and Spanish?

The consent banner and its copy in each language, and one scan per domain, for up to 3 domains or 3 languages. It costs US$1,500.

### How many trackers and consent managers can the checker recognize?

The engine reused from PP10 has signatures for 20 tracking providers and 8 consent managers, and the browser bookmark applies the same rules to a single capture.

### Is the consent checker open source?

Yes, the repository is published on GitHub under the MIT license, and the fonts are under SIL OFL 1.1.

### Does this consent fix page use cookies or tracking pixels itself?

No. The page uses no cookies, analytics or ad pixels and its fonts are served from the same site; you can check it with the bookmark.

### What is the accessibility plus consent bundle?

The WCAG 2.2 AA store package (N2) plus this consent fix, done in one visit to your theme with one report.

### My store only sells in the US: is the consent fix still useful?

It can be: the fix honors the GPC signal and adds a Do Not Sell or Share link for US visitors, along with the banner and tag setup. Which state laws apply to you is for your lawyer to decide.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [Consent fix · Essential · 50% deposit · US$300](https://www.creem.io/payment/prod_5vmgvkG1uVnokIgQPyWZUJ)
- [Consent fix · Complete · 50% deposit · US$500](https://www.creem.io/payment/prod_4tl0RRRDUK08RVDIWT4oQv)
- [Consent fix · multi-domain or multi-language · 50% deposit · US$750](https://www.creem.io/payment/prod_6jonzsbt1t1wSYtU3VtzTh)
- [Consent monitoring · Basic · US$49/month](https://www.creem.io/payment/prod_7iR2i0Y0YX4rSQvvefefAq)
- [Consent monitoring · Plus · US$99/month](https://www.creem.io/payment/prod_2QU7hZT4VGMseMd3SSsv6X)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
