---
title: "Cookie consent monitoring for websites | Jeiperd"
description: "Weekly scan of your verified site for trackers that fire before consent or after Reject. Basic US$49 or Plus US$99 a month, no lock-in. Book a 15-min call."
url: "https://n15-correccion-consentimiento.vercel.app/consent-monitoring/"
lang: "en"
updated: "2026-12-04"
---

## Plans

### Basic · US$49/month

Weekly scan of 1 verified site.

### Plus · US$99/month

Weekly scan of up to 3 domains, with alerts.

## What each scan checks

- A new marketing tracker loading before consent, with no interaction with the banner, with and without the browser's GPC signal.
- A new finding compared with the previous scan, such as Consent Mode granted by default or a hidden “Reject”.
- Trackers that keep loading after the visitor rejects.
- Findings resolved since the previous scan.

## How it starts

- Written authorization from the site owner.
- You publish an ownership token on your site: a meta tag named n15-verificacion or the file /.well-known/n15-verificacion.txt. Without the token, nothing is scanned.
- Each scan is saved with its date in your site's history and compared with the previous one.
- When a new tracker appears before consent, you get an email alert.

## Tested on the PP10 demo store

Offline demo with the two real scans PP10 made of its demo store: going from broken to fixed shows 7 findings resolved; going back from fixed to broken raises 6 alerts of new trackers before consent.

[PP10](https://pp10-verificador-consentimiento.vercel.app/)

## Terms

- Monthly, no lock-in: cancel by email and billing stops the following month.
- Your access and scans are kept only while monitoring lasts and are deleted at the end.
- Payment through Creem, merchant of record.

### Not included

- Fixing what the scan finds: that is the fixed-price consent fix
- Server-side tagging, which a browser scan cannot see
- Scanning sites without the owner's authorization
- Legal advice or a promise of compliance

[Need the fix first? Consent Mode v2 and cookie banner fix](https://n15-correccion-consentimiento.vercel.app/consent-fix/)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)

## Frequently asked questions

### What is cookie consent monitoring?

A scheduled scan of your site that checks whether marketing trackers load before visitors choose, or keep loading after they reject, and compares each result with the previous scan.

### How much does consent monitoring cost per month?

Basic is US$49 a month for a weekly scan of 1 verified site. Plus is US$99 a month for a weekly scan of up to 3 domains, with alerts.

### What is the difference between the Basic and Plus monitoring plans?

Basic covers 1 verified site. Plus covers up to 3 domains and includes alerts. Both scan weekly.

### How often does the consent monitoring scan run?

Once a week, on both plans.

### Why would trackers start firing before consent again after a fix?

Sites keep changing: a new plugin, a pixel pasted into the theme, a tag added in Google Tag Manager without the consent trigger, or a CMP update. Any of these can undo a correct setup.

### What triggers an alert in consent monitoring?

A marketing tracker that was not loading before consent in the previous scan and now does, with no interaction with the banner, with or without the browser's GPC signal.

### Does the monitoring also check what happens after a visitor clicks Reject?

Yes. It flags trackers that keep loading after the visitor rejects.

### What is the GPC signal and why does the scan test with it?

Global Privacy Control is a browser setting that tells sites the visitor opts out of the sale or sharing of their data. The scan checks behavior with and without it, because sites often ignore it.

### How do you verify that I own the site before monitoring it?

You give written authorization and publish an ownership token on the site, either as a meta tag named n15-verificacion or in the file /.well-known/n15-verificacion.txt.

### What happens if the ownership token is removed from my site?

Without the token, no scan runs. That prevents anyone from monitoring a site they don't own.

### Is the ownership token a secret I need to protect?

No. It is meant to be public on your site. It is generated per domain from a secret that stays with me, so it only proves that the domain was verified.

### Do you need access to Google Tag Manager or my CMP for monitoring?

No. The scan loads your site in a browser like a visitor would. Access is only needed for the fix, not for monitoring.

### Does consent monitoring fix the problems it finds?

No. Monitoring finds and reports. Fixing is the fixed-price consent fix, or your own team can fix it.

### Do I need the consent fix before I can buy monitoring?

Monitoring is sold separately. It is most useful once the site is set up correctly, so that each scan shows when something breaks again.

### Can I cancel consent monitoring at any time?

Yes. It is monthly with no lock-in: cancel by email and billing stops the following month.

### How do I pay for consent monitoring?

Through Creem, the merchant of record, with the link on the page. It is a monthly subscription.

### What happens to my scan history when I cancel?

Your access and scans are kept only while monitoring lasts and are deleted at the end.

### Is the scan history kept for each week?

Yes. Each scan is saved with its date in your site's history, and the next one is compared against it.

### What scanner does consent monitoring use?

The engine of PP10, the public consent verification project linked from the page.

### Has the monitoring been tested on a real store?

On the PP10 demo store, not on a client. Using its two real scans, going from broken to fixed showed 7 findings resolved, and going back showed 6 new-tracker alerts.

### Which trackers can the monitoring detect?

Marketing and analytics tags the PP10 engine recognizes, such as Meta, Google and TikTok, along with their requests and cookies.

### Can the monitoring see server-side tagging?

No. It sees what a browser sees. Tags sent from your server don't appear in a browser scan.

### Does the monitoring check Consent Mode v2 settings?

It reports new findings compared with the previous scan, and the PP10 engine's findings include Consent Mode being granted by default.

### Will the monitoring scan slow down or affect my site?

It loads pages the way a visitor's browser would, once a week, so the load is similar to a few visits.

### Does the monitoring click Accept in my cookie banner?

The scans include scenarios without touching the banner and after rejecting, which are the ones that show trackers firing without consent.

### Can I monitor a Shopify or WooCommerce store?

The scan works on any public site whose owner authorizes it and publishes the ownership token, whatever platform runs it.

### How many domains can I monitor on the Plus plan?

Up to 3 domains.

### What if I have more than 3 domains to monitor?

Plus covers up to 3. For more, write before subscribing so we can agree on the scope.

### Does monitoring cover every page of my site?

It scans the verified site on a schedule; it is not a crawl of every URL. If certain pages matter most, such as checkout, mention them when you sign up.

### Is consent monitoring the same as the scan inside Cookiebot or OneTrust?

No. Those scanners list the cookies they find. This monitoring checks when trackers fire relative to the visitor's choice and alerts you to new ones before consent.

### Does consent monitoring make my site compliant with GDPR or CCPA?

No. It documents what a browser saw and when. It is not legal advice and does not promise compliance.

### Can I show the monitoring results to my lawyer or DPO?

Yes. The history shows dated scans and findings, which can help your lawyer or DPO see how the site behaved over time.

### Who receives the email alert?

The contact you give when you subscribe, usually the site owner or whoever manages your tags.

### What should I do when I get a new-tracker alert?

Find the tag that changed, often a new plugin or a tag added without a consent trigger, and fix or remove it. The CMP guides on the main page are free to use.

### Is monitoring useful if I run few ads?

It depends on how often your site changes. If tags rarely change, the free one-page check after each change may be enough; monitoring is optional.

### What is the difference between the free bookmark check and monitoring?

The free check runs once in your browser on one page you open. Monitoring runs on a schedule, keeps a dated history and alerts you to new trackers.

### Is there a discount on monitoring for clients of other Jeiperd services?

The 10% bundle discount listed on the main page applies to the fix for clients of the accessibility or security packages. No monitoring discount is listed.

### Does the monitoring use cookies on my visitors?

No. The scan runs in a separate browser on my side; it adds nothing to your visitors' browsers.

### Can consent monitoring detect a hidden Reject button?

The PP10 engine checks the banner buttons, and a new finding like a missing or hidden first-layer Reject appears when it changes between scans.

### Does monitoring check the Do Not Sell or Share link for US visitors?

The PP10 engine includes that link among its findings, so its disappearance shows up as a new finding.

### What does a resolved finding mean in the monitoring history?

Something flagged in the previous scan no longer appears. It confirms a fix worked.

### Why is the first scan different from the following ones?

With no previous scan to compare, the first one reports each high-severity finding as it is. Later scans report only what changed.

### Do you monitor sites without the owner's permission?

Never. Only sites whose owner authorized it in writing and published the ownership token.

### Can an agency monitor its clients' sites?

Yes, if each site owner gives written authorization and publishes the ownership token. Plus covers up to 3 domains.

### Does monitoring work if my site blocks external scripts with a CSP?

Yes. Unlike the bookmark check, the scheduled scan doesn't inject a script into your page, so your CSP does not block it.

### Where is my monitoring data stored?

In your site's scan history on my side, kept only while monitoring lasts and deleted at the end. It is not published or shared.

### Can I switch from Basic to Plus later?

Yes. Cancel Basic by email and subscribe to Plus with its own link; both are monthly with no lock-in.

### Who is behind the consent monitoring service?

Jeremy López, of Jeiperd Solutions, in the Dominican Republic (UTC-4).

### Why does Google care whether ad tags respect consent?

For visitors in the EEA, Google asks advertisers using its ads features to send consent signals such as ad_user_data and ad_personalization. Tags that fire without consent can break that setup.

### Can monitoring tell me which change in my site caused a new tracker?

It tells you which tracker appeared and in which scan, with its date. Matching that to the change you made that week, such as a new plugin or tag, is usually quick.
