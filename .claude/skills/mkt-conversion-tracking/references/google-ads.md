# Google Ads

Forms and bookings, phone calls, statuses, the gclid chain, and the failure catalog. The agent usually cannot log into the user's ad account, so account steps say where to click and what to report back; website/GTM steps it may do directly. Full click-by-click setup is in the detail files at the end.

## Rules that prevent most damage

- **Never install two senders for one real-world action.** Before installing, check page source and the GTM container for an existing `AW-` ID, a `gtag('event', 'conversion', ...)` call, an existing Google Ads conversion tag, and (for calls) `phone_conversion_number` snippets or a third-party number-swap script. If the same action is already tracked, fix or replace that setup instead of adding a second one. Two tags for one form, or a website tag plus a GA4 key-event import both set to Primary, is the classic double count.
- **Pick one install path.** If the site has a `GTM-` container, use GTM (Path A); if not, paste code in `<head>` (Path B). Never both.
- **One Primary action per real-world action.** Demote duplicates and soft signals (such as `tel:` clicks once answered-call tracking is live) to Secondary, or bidding counts every lead twice.
- **Auto-tagging must be on** (Admin > Account settings > Auto-tagging, "Tag the URL that people click through from my ad"). Without the `gclid` it appends, tagged conversions cannot be credited and website call numbers never swap. If it is on but landing URLs have no `gclid`, a redirect is stripping URL parameters.
- **A test submission proves the tag fires, not that a conversion was credited.** Website conversions only count after a real ad click. Never judge a reporting window ending less than 3 days ago: conversions post against click date and keep arriving late.

## Forms and bookings: setup from zero

Detection recipes cover 22 form/booking tools plus 4 universal patterns (phone clicks, file downloads, thank-you pages, generic AJAX forms); canonical event names are in `../assets/gtm-recipes/event-map.json` and `../assets/snippets/README.md` (e.g. Gravity Forms pushes `gravity_form_submitted`). Collect: Conversion ID, Label, auto-tagging on/off, and the action's Status whenever verification is in question.

1. **Create the conversion action.** Goals icon > Conversions > Summary > + Create conversion action (older accounts: + New conversion action) > Website. Skip "Automatically without code" and add manually; the automatic route counts page loads, not submissions. Category Submit lead form (Book appointment for Acuity, Cal.com, Calendly, Wix Bookings), a clear name, value off or one value per conversion, counting **One**. Status "Unverified" is normal at this point. No Goals menu means Smart Mode; switch to expert mode first.
2. **Grab the ID and Label.** Click the action's name > Tag setup > "Use Google Tag Manager" (or "Install the tag yourself", where they sit after `AW-` and after the slash in `send_to`). ID is all digits, Label a short mixed-case string; strip any `AW-` prefix. No Tag setup section means a URL-based or imported action with no label: recreate it manually.
3. **Path A (GTM, recommended).** Build one import file bundling the detection tag, conversion tag, and Conversion Linker:
   `python3 ../scripts/build_recipe.py --tool {tool} --send google-ads --conversion-id {id} --conversion-label {label} -o import-me.json`
   (standard library only, runs from any folder). In GTM: Admin > Import Container > choose the file, Existing workspace, **Merge**, Rename conflicting tags/triggers/variables. Preview should show roughly 3 tags and 1 trigger, no deletions; deletions mean Overwrite was chosen, so stop. If a Conversion Linker already existed, keep one and delete the renamed duplicate. Then Preview, submit a test entry (ask first on a production site), confirm the tool's event appears exactly once and "Google Ads Conversion" fired, then Submit > Publish. Event never appearing suggests a cross-domain iframe or the wrong tool; appearing twice means the snippet is installed twice.
4. **Path B (no GTM).** Paste the matching `../assets/snippets/{tool}.js` in a `<script>` tag in `<head>` via the platform's custom code setting, then the Google tag plus a dataLayer listener that fires `gtag('event', 'conversion', {'send_to': 'AW-{id}/{label}'})` when the canonical event is pushed (exact code in the form-setup detail file). Verify with `window.dataLayer.filter(e => e.event)` in the console (event exactly once) and a Network request to `googleadservices.com` or `google.com` containing `/pagead/conversion/` with the ID and label. No request usually means an unreplaced placeholder or a mismatched event name; a 400-style response often means a wrong label.
5. **Acuity only, either path.** Also paste `../assets/snippets/acuity-scheduling-field.html` into Acuity's Custom Conversion Tracking field (Integrations > Custom Conversion Tracking) with the site's address in `SITES`, or no booking reaches the page. Count only events where `acuity_type` is `appointment`; Acuity also runs that field for package and gift-certificate purchases.
6. **Confirm auto-tagging** as above; clicking one of their own ads should land on a URL containing `?gclid=`.

**Enhanced conversions.** The base setup sends no lead email. The free next step is browser-side: enable enhanced conversions on the action and supply user-provided data in GTM (automatic detection, CSS selector, or dataLayer variable) or the Google tag. It rides the same blocker and cookie losses as the tag; server-side paths are the alternative where blockers or iframes hide the email. See `server-side.md` if match quality matters.

### Verification, in order

Tag Assistant (tagassistant.google.com) with a test submission confirms the tag fires on the detection event. Status "Unverified" is normal up to 48h, occasionally 72, then should become "Recording conversions"; "No recent conversions" means healthy but quiet, and a stuck status's Troubleshoot link launches Tag Assistant. Only a real ad click plus submission, checked next day, proves crediting. Apply the 3-day rule and one-Primary scan above. Even perfect browser-side setups typically miss 10–30% (audience-dependent) to blockers, Safari cookie limits, and cross-device journeys: environmental, not a bug (`discrepancies.md`).

## Call conversions

Pick by what bidding should optimize toward:

| Option | Counts | Use when |
|---|---|---|
| `tel:` click (`phone_click`) | Taps/clicks on `tel:` links: intent, not answered calls | Baseline or Secondary signal when forwarding numbers/trackers are unavailable; free, every country |
| Calls from ads | Calls from call/location assets or call ads meeting a minimum length | Always enable alongside call/location assets; free, eligible countries, Ads traffic only |
| Website call conversions | Calls to a dynamically swapped Google forwarding number after an ad click, minimum length met | Default free answered-call path for Google-Ads-only local businesses; plain-text numbers only |
| Third-party tracker (CallRail, CallTrackingMetrics, Invoca, WhatConverts) | Answered calls, recordings, duration, qualification across all channels via dynamic number insertion | Cross-channel attribution, recordings/IVR, or no Google forwarding numbers; paid |
| Offline import | Qualified/booked/closed calls from CRM/call log | Optimize on booked/qualified, not every ring. Needs `gclid` or normalized phone/email; Calls via uploads matches caller + start time, needs forwarding numbers, unavailable in Phone call lead |

Rules:

- `../assets/snippets/phone-click.js` counts intent: desktop clicks may never dial, mobile taps can cancel. Install via `build_recipe.py --tool phone-click --send google-ads --conversion-id {id} --conversion-label {label}` or the form paths, and tell the user it is not answered-call tracking. Drop `phone_number` and `link_text` from the push if the page shows visitor-specific rep numbers (PII rule in `../assets/snippets/README.md`).
- **Replace or demote the `tel:` click action to Secondary** as soon as Website call conversions, a tracker, or offline imports cover the same number.
- **Layer Calls from ads with Website call conversions**; they cover different surfaces and do not overlap. Never run two number-swap scripts on the same displayed number.
- Pre-check existing `AW-`, `phone_conversion_number`, GTM call tags, third-party DNI, and Phone/Primary `tel:` actions. Confirm country eligibility; collect the exact displayed phone string everywhere it appears.

Setup essentials:

- **Calls from ads:** Admin > Account settings > Call reporting **On**. Edit an existing Calls from ads action rather than creating a second; otherwise Goals > Conversions > Summary > + Create > Conversions from phone calls > Calls from ads. Category Phone call lead (or Contact), Count **One**, length default **60s** (30s if quick bookings finish faster; 90–120s if noisy), Primary if bidding optimizes on calls; confirm asset campaigns include the goal. No Call reporting/forwarding in the country: fall back to `phone-click.js`, a tracker, or offline imports.
- **Website calls:** with Call reporting on, create Conversions from phone calls > Calls from website visits > "Someone calls a number shown on my website" (also needs a call asset linked at account, campaign, or ad group level). Same category/count/length choices; enter Phone number and Destination number matching the site; report back Conversion ID, Label, and the exact displayed string. The default tag tracks **one number per page**; several numbers need one config per number (`phone_conversion_css_class` only marks elements, it does not add numbers).
- **Install the swap tag one way only:** GTM "Google Ads Calls from Website Conversion" tag (number in national format, no leading `+`, character-for-character, or CSS selector; All Pages; Linker on All Pages), or `gtag('config', 'AW-{id}/{label}', {'phone_conversion_number': '{exact string}'})` after the single base tag. Number must be plain continuous text; update mobile `tel:` hrefs via `phone_conversion_callback` or taps dial uncounted. Google swaps only on detected ad clicks, so auto-tagging/Linker are required.
- **Verify:** `#google-wcc-debug` in incognito, blockers off, click **Force**; every instance and `tel:` href must swap to a Google placeholder. Confirm both tags in Tag Assistant. Real numbers appear only on ad-click visits, conversions only past minimum length; Unverified should clear within 48h of tagged traffic. Force failing points to Category H.

## Diagnosis

Compiled August 2026 (sources in the diagnostics detail file). Fix assets: `../assets/snippets/`, `../assets/gtm-recipes/`, merged by `../scripts/build_recipe.py`.

### Check these surfaces first, in order

1. **Status column** (Goals > Conversions > Summary), the highest-value signal:
   - **Unverified:** tag never seen. Normal a few hours to 48h after setup; persisting for days means never installed, wrong ID/label, or firing where nobody visits.
   - **Recording conversions:** seen, conversions in last 7 days. Healthy.
   - **No recent conversions:** tag detected, zero in 7 days. Tag works; low volume or unreachable snippet page, not necessarily broken.
   - **Tag inactive / Inactive:** tag no longer seen and no conversions in 7 days, with last-detected and last-conversion dates. The last-detected date dates the breakage: ask what changed on the site/GTM/plugins that day.
   - **Needs attention:** active with errors, commonly enhanced-conversions data. Open Diagnostics.
   - **Misconfigured:** worked, now records nothing due to a setup error or broken tag. Most urgent; not the same as Unverified (never seen).
   - **Awaiting conversions:** none in 7 days, expected if created under 48h ago, campaigns paused, or traffic too low. Check campaigns are running before diagnosing the tag.
   - **Removed:** deleted/disabled, or manually deleted/archived by someone (possibly a previous agency). Ask before recreating.
   Tag Diagnostics grades tags excellent/good/needs attention/urgent, and three enhanced-conversions reports exist (web tag, web API, leads); ask which screen the user means.
2. **Troubleshoot flow:** hovering Unverified/Tag inactive/Needs attention launches Tag Assistant.
3. **Diagnostics tab** (Goals > Summary > Diagnostics): Excellent / Good / Needs attention / No recent data / Urgent, plus alerts for missing user_data, formatting errors, low match rate.
4. **Auto-tagging** setting; also required for offline/CRM imports.
5. **Other surfaces:** "Maintain your Google tag" redirect warning; action settings (count One/Every, click window default 30d, attribution model, Primary/Secondary); Segment > Conversions > Conversion action to see which action produced the numbers; "by conv. time" columns, since conversions otherwise report against click date.

### Tag anatomy, network proof, gclid lifecycle

- IDs: `AW-` Google Ads, `G-` GA4, `GTM-` container, `DC-` Floodlight. A page with only `G-`/`GTM-` can still work if Ads conversions run through GTM; check container contents before declaring the tag missing. Event snippet: `gtag('event', 'conversion', {'send_to': 'AW-{id}/{label}', 'value': 0.0, 'currency': 'USD'})`, in page-load (thank-you) or click (`gtag_report_conversion(url)`) variants. GTM pattern: container snippet plus a Google Ads Conversion Tracking tag and a Conversion Linker on All Pages.
- Network proof: `googleadservices.com/pagead/conversion/{ID}/?...label={LABEL}`, or consent-aware `google.com/pagead/1p-conversion/...` and `.../ccm/collect`. `gcs` encodes consent (`G111` granted, `G100` denied), `gcd` is Consent Mode v2 state; `gcs=G100` means modeled at best, not recorded.
- gclid lifecycle: auto-tagging appends `?gclid=` (iOS/privacy contexts use `gbraid`/`wbraid`); it must survive every redirect; Google tag / Conversion Linker stores it in first-party cookies `_gcl_aw` (gclid), `_gcl_gb` (wbraid/gbraid), `_gcl_dc` (dclid), with the Linker firing on all pages before conversion tags; the event snippet sends it with the ping. Google keeps gclid 90 days (older offline imports fail) and the conversion must land inside the click window (default 30d).
- Chain test: visit `landingpage?gclid=TEST123`, confirm it survives redirects, check `_gcl_aw` contains TEST123, submit, look for the conversion ping.

### Failure catalog, by category

Codes match the diagnostics detail file.

- **A. Tag missing/never firing:** never installed or wrong pages; removed in redesign/migration/plugin update; GTM changes unpublished; wrong ID/label (Preview fires, Ads records nothing; compare character-for-character); wrong account/MCC confusion; performance/caching layers (Rocket Loader, JS-delay, CSP) blocking the tag.
- **B. Tag fires, moment missed:** GTM Form Submission trigger not firing on AJAX forms; cross-origin iframe (Typeform, Calendly, HubSpot, Jotform) hiding submissions and `_gcl_aw`; redirect killing the ping in flight; thank-you URL changed or trigger mismatch; inline success with no thank-you page; overcounting from per-pageview snippets, reload recounts (Count=Every), hardcoded gtag plus GTM, or tag plus GA4 import both Primary.
- **C. Click ID chain broken:** auto-tagging off; gclid stripped by redirects (test `curl -IL "https://landingpage?gclid=TEST123"`; fix with final URLs or query-string forwarding); Conversion Linker missing; cross-domain journey scoping `_gcl_aw` to the first domain; gclid lowercased/truncated; no ad click in the test path (false alarm).
- **D. Consent and privacy:** Consent Mode misconfigured after CMP install (30–90% drops; `gcs=G100` persisting after accept; since March 2024 Google requires `ad_user_data`/`ad_personalization` for EEA, with stricter enforcement from July 2025 widely reported but not formally announced); denied traffic dropped or modeled independently by Ads and GA4 (`url_passthrough: true` partially recovers); ad blocker/ITP baseline loss of typically 10–30%.
- **E. Account configuration:** action Secondary (counts only in "All conversions", no Smart Bidding) or two Primaries; window too short or lag misread (processing hours to 72h, GA4 imports +1–2 days; do not judge the last 3 days); Count Every instead of One for leads; campaign custom goals excluding the action.
- **F. GA4 imports:** key event not marked/imported, accounts unlinked, data-sharing off (imports count forward only); GA4 vs Ads mismatch is constant and usually not a bug (click-date vs event-date, attribution, view-through/cross-device, separate consent modeling, lag, timezone). 10–30% divergence is normal; pick one source of truth per action.
- **G. Offline/CRM and enhanced conversions:** upload errors (gclid over 90d, click too recent ~6h, timezone-broken times, unknown click, wrong action source, unnormalized data: lowercase emails, E.164 phones, SHA-256); gclid never captured into the CRM (hidden field reading `_gcl_aw`, not just the URL, surviving multi-step forms); enhanced conversions enabled without user_data mapping or with broken selectors (verify hashed `em`/`pn` on the ping); enhanced conversions for leads needing the same normalized identifiers at capture and upload; Google-hosted lead form assets counting natively, leads held 30 days without webhook/CRM delivery.
- **H. Phone calls:** number not swapped due to format mismatch, split markup, or image/SVG (test with `#google-wcc-debug` Force; render continuous plain text or use `phone_conversion_css_class`; `tel:` href needs the callback); third-party DNI competing for the swap (one owner per number, else import from the tracker); minimum call length mismatched to real inquiries (tune from duration distributions); auto-tagging off, Linker missing, or gclid stripped; `tel:` intent mistaken for or double-counted with answered calls; Call reporting off, ineligible country, or asset/goal mismatch; consent denial, blockers, or SPA routes rendering the number after a Pageview-only tag (re-fire on History Change or mount).

### Ranked prevalence

1. Tag/trigger never fires for the real form flow (B1/B2/B4)
2. Tag removed or GTM unpublished after site changes (A2/A3)
3. Secondary vs Primary / column misreading (E1)
4. Consent Mode misconfiguration post-CMP (D1)
5. gclid chain broken (C1–C3)
6. Wrong ID/label or wrong account (A4/A5)
7. GA4-import confusion and mismatch panic (F1/F2)
8. Timing misreads (E2)
9. Duplicate counting (B6)
10. Offline/enhanced-conversion import failures (G1–G4): lower volume, highest per-case complexity

### Audit order

1. Account surface: statuses and last-detected dates, Primary/Secondary, counts, windows, auto-tagging, campaign goals, Diagnostics, segment by action.
2. Date correlation: flatline date vs deploys, GTM versions, CMP installs.
3. Page source: `AW-`/`GTM-` on landing and thank-you pages, duplicates, consent defaults.
4. Live walk: `?gclid=TEST` redirect survival, `_gcl_aw`, submit, conversion ping and `gcs` value, Tag Assistant.
5. Attribution back end: GA4 link/import, CRM gclid capture, upload errors, enhanced-conversion diagnostics.
6. Only then conclude "tracking is fine, the campaign just isn't converting". See also `audit-playbook.md`.

## Detail Files

- `google-ads-form-setup.md` (same folder) — full form/booking click-by-click, including no-GTM head code verbatim. Open with `muse.read` when wiring a form/booking tool.
- `google-ads-call-setup.md` (same folder) — full call setup and swap-tag code. Open with `muse.read` when choosing or wiring a call path.
- `google-ads-diagnostics.md` (same folder) — complete A–H failure catalog, prevalence, fixes, sources. Open with `muse.read` when a status/category needs the complete entry.
