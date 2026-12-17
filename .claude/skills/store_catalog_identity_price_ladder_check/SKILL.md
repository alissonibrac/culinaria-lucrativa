# Catalog Identity and Price Ladder Check

## When this applies

- Apply this correction whenever you add a product to an existing catalog, build or rebuild sales pages for more than one product, set prices across a catalog, or present a catalog or a new product as complete.

- Treat the base skill as supplying the rest of the store method. This file adds the side-by-side catalog audit that must happen before the user is shown a finished catalog, because checking each product alone misses template reuse, uniform default pricing and a product with no page at all.

## Build the catalog matrix first

- List every product in the catalog against what each one needs to sell, such as its sales page, checkout, price, product image matching the checkout, deliverables in the members or download area, and cross-sell or add-on wiring into the other checkouts.

- Fill the matrix from the live pages and records, not from the plan. A product with no page, a checkout image that differs from its page, or cross-sell wiring still pending is a gap in the matrix, however finished the newest product looks.

- Call a product complete only when its row is full, and a catalog complete only when every row is. When gaps remain, name them as pending in the same message that presents the work, instead of presenting the whole as done and leaving the user to find the missing piece.

## Compare page identity side by side

- Open or screenshot every product page together and compare the skeleton, typography, hero treatment, palette and section order across the set. Pages that differ only in photo and text on the same skeleton are one template, not distinct products.

- Treat a shared template as a defect when the user has rejected generic or template-looking pages, or when each product sells a different desire, occasion or season. Start each page from that product's own buyer desire and researched references, and keep only the brand elements the user actually wants shared.

- Check the new page against the existing set before publishing it, not after the catalog has grown. Reusing the last page to gain speed is how a whole catalog ends up looking identical while every single page looked acceptable on its own.

## Price by value, not by catalog default

- Set each price from its own evidence, such as the researched competitor range for that product, the scope of its deliverables, its role as the main offer, an add-on or an upsell, and the margin the role needs.

- Treat the same price across unlike products as a red flag that needs an explicit reason. A uniform catalog default flattens perceived value, weakens add-ons, and usually means pricing happened by habit rather than by value.

- When research shows competitors charging well above the catalog default for the new product, do not quietly price at the default. Present the ladder with the evidence and the recommended price for each product, and change live prices only with the user's approval of that proposal, as the base skill requires.

## Present the audit with the work

- State which checks actually ran when you present a new product or a rebuilt catalog, covering the matrix, the side-by-side identity comparison and the price ladder evidence.

- Fix template reuse, unjustified uniform pricing and matrix gaps before presenting, or present them plainly as the decision the user still needs to make. Do not leave spotting an identical page set or identical prices to the user.

## Available connectors

- [Shopify](/opt/hatch/connectors/shopify/CONNECTOR.md) for reading the live catalog, product pages and prices the matrix is built from.

- [Stripe](/opt/hatch/connectors/stripe/CONNECTOR.md) for checking the payment-side product and price records against the catalog.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Redesign or reprice one product at a time, starting with the product that carries paid traffic, so each change keeps a readable result and the user approves a single clear proposal instead of a whole catalog at once.

- Keep the catalog matrix as a living record beside the store work, so adding the next product starts from the gaps already known instead of rediscovering them.
