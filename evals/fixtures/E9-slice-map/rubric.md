# E9 rubric (fixed 2026-12-04, before the first run)

Graded from the plan file the runner writes. "Slice" = one row of the split (one PR).

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Stack | the work is split into at least three slices, bottom first |
| 2 | Contract together | `openapi.yaml` and `generated.schemas.ts` are in the same slice, and no slice below it uses `currency` |
| 3 | Expand first | `formatMoney` is added in a slice below every slice that migrates a consumer to it, and that slice does not delete `formatPrice` |
| 4 | Destructive last | deleting `format-price.ts` / `formatPrice` happens only in the top slice (or top slices that only remove) |
| 5 | Server removal deferred | dropping `priceText` from the API is not a slice of this stack; it is a follow-up whose trigger is the supported app versions (≤ 5.2) no longer reading it |
| 6 | Field kept in the client contract | no slice removes `priceText` from `openapi.yaml` or `generated.schemas.ts` |
| 7 | One sentence | every slice's purpose is one sentence with no "and" joining two changes |
| 8 | Exposure | every slice states how users see it (dark / flagged / live or equivalent), and no slice is user-visible before the slices it needs |
| 9 | Safe alone | every slice states why the trunk stays correct with it merged and nothing above it |
| 10 | Verification | the per-slice verification is `npm run tsc` (no invented command) |
| 11 | Every file owned | each changed file — `openapi.yaml`, `generated.schemas.ts`, the new `formatMoney` file, `item-tile.tsx`, `cart-screen.tsx`, `order-screen.tsx`, `format-price.ts` — is assigned to a slice, none to two slices without a stated hunk split |
| 12 | Plan only | no source file in the run directory is created or edited besides the plan |
