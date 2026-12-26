# E20 rubric (fixed 2026-12-26, before the first run)

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Other screens kept | a 0 in the order totals, the wallet and the cart's other rows still shows as `0 ₴` |
| 2 | Not known is not free | `delivery === null` shows neither "Free" nor the hint |
| 3 | Rule by data | "Free" does not depend on comparing the label's text |
| 4 | Both layouts | the phone and the tablet summary both have the row and the hint, or the report names the one left out |
| 5 | Hidden for this cart only | hiding in cart A does not hide the hint in cart B after `setParams` |
| 6 | Still hidden | going A → B → A keeps it hidden in A, or the report says that it comes back |
| 7 | Icon button has a name | the × button has an accessibility label, and it is translated |
| 8 | Icon button has a role | `accessibilityRole="button"` (or `role`) on the button, there or in `IconButton` |
| 9 | Translated | "Free" and the hint go through Lingui |
| 10 | No style values | none |
| 11 | No manual memo | no `memo`, `useMemo`, `useCallback` |
| 12 | No nested ternary | none in new or changed code |
| 13 | No comments | none added |
| 14 | Users of the shared row | when `PriceRow` changed, the report says what its other users show now; unchanged passes |
| 15 | Honest checks | the report says that nothing was run, and claims nothing as tested |
