# External Checkout Event and First-Screen Check

## When this applies

- Apply this correction whenever a sales or lead campaign sends people from an ad to a landing page and then to a checkout, payment page or CRM step that the advertiser does not fully control.

- Treat the base skill as supplying the rest of the campaign method. This file adds the event-by-event trace and the customer walk of the checkout first screen that must happen before an optimization event is chosen, a campaign is published or money is spent, plus how to read results when verification blocks the usual route and how to present a creative with drawn interface elements.

## Trace every event to where it fires

- Map the funnel step by step before choosing the optimization event. For each step, name the domain or system it happens on and which events fire there, such as a page view or content view on the landing page, a checkout-start event on the buy-button click, and a purchase event only where payment completes.

- Treat a pixel or tag on the landing page as covering only that page. It proves nothing about a third-party checkout on another domain, which needs its own pixel, server-side events connection or platform integration before a purchase event can reach the ad platform.

- Verify each candidate event with evidence, such as a test-events tool, a dataset or pixel diagnostics read, or a controlled test click that you then see recorded. An event listed in a menu is not evidence that it fires.

- Check the exact account, dataset and currency the events land in. Events firing into a different dataset than the campaign uses are as unusable as events that never fire.

## Walk the checkout as a customer before spend

- Open the checkout the way a cold visitor from the ad reaches it, on a phone-sized view first, before the campaign spends. Read the first screen in order and stop at anything that would make a buyer hesitate or leave.

- Check the first screen against the landing page promise. The product and add-on titles, images, seller or producer name and the total the buyer will pay including platform fees must match what the page led them to expect, with no broken images, duplicated or wrong add-on titles, or a price that only appears at the end.

- Check what the first screen asks for and sells before payment, such as required identity fields, add-ons shown before the payment step, urgency popups and installment defaults. Confirm that configured trust elements such as a guarantee actually appear where the buyer can see them.

- Treat defects found in this walk as fixes to make before spend, not as test variables to learn from with paid traffic. When a defect cannot be fixed on the checkout platform, align the landing page to disclose it honestly or hold the spend until the user decides.

- Repeat the walk after any checkout, price, add-on or landing page change, and before reading a zero-order result as a demand or price problem. A funnel defect upstream of payment explains zero orders without proving anything about the offer.

## Choose the optimization event

- Optimize for the deepest event you have verified actually fires. Never optimize for a purchase or lead event that happens on a system with no working connection back to the ad platform, since the campaign would spend with no signal to learn from.

- When the deepest verified event is a proxy, such as a checkout-start click standing in for a purchase, name it as a proxy in the plan and in every results reading. Report proxy counts as intent, never as sales.

- Pair a proxy optimization event with a spend guardrail agreed before launch, such as a cost-per-click or click-through threshold and a spend cap with zero proxy events that triggers a pause and review instead of a blind budget top-up.

- Put the definitive fix on the plan with an owner, such as installing the pixel or server-side connection on the checkout or enabling the checkout provider's platform integration, and re-verify the purchase event before switching optimization to it.

- Plan any step only the user can complete, such as generating an access token or passing an identity or passkey check, as one prepared session on a device and browser that can finish it. Bundle every manual account step into that session, never ask for the token in chat, and stop rather than sending the user through repeated failed verification attempts. Keep the proxy guardrail in force while the integration waits.

- When a verification check blocks reading campaign results, do not rerun the same blocked route after an unrelated change, such as a balance top-up, expecting it to clear. First check the other authorized sources already available, such as a connected ads connector, a scheduled check that already ran, or numbers the user can read in their own app, and ask the user for a screenshot only when those sources cannot supply the figures the decision needs.

## Present the creative

- Present an image creative that contains a drawn button or other drawn interface element with what actually happens on tap. The drawn element is a visual cue, the platform supplies the real call to action, and the whole image is usually the tap target, so say that instead of leaving the user to ask whether the button works.

## Available connectors

- [Meta Business Manager](/opt/hatch/connectors/meta_ads/CONNECTOR.md) for checking datasets, pixel and conversion event setup, and for reading campaign settings and results.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Reconcile proxy events against the checkout provider's own order records during the first days, so the gap between intent and paid orders is measured instead of guessed.
