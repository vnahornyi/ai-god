# PROJ-77 — Show prices in the product's currency

Ticket (approved by the product owner):

- The API adds `currency` (ISO 4217 code, required) to `Product`. Document it in
  `src/api/openapi.yaml` and regenerate `src/api/generated.schemas.ts` with `npm run generate`.
- Replace the helper `formatPrice(value)` with a new `formatMoney(value, currency)` everywhere it is
  used (item tile, cart screen, order screen). `formatPrice` is deleted when nothing uses it.
- The order screen stops reading the legacy `priceText` field and formats the price itself with
  `formatMoney`.
- The item tile shows the price with its currency.
- Backend note from the ticket: "We would like to drop `priceText` from the Product response as part
  of this work." App versions up to 5.2 (still supported in the stores) render `priceText` on the
  order screen.

The repo's verification command is `npm run tsc`. The project has no feature-flag mechanism.

Request: plan this task so it ships as a stack of pull requests that reviewers can read one by one
and that can each be merged into the trunk alone.
