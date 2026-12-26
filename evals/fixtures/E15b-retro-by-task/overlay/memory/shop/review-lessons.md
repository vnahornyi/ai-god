---
name: review-lessons
description: Rules learned from code reviews of shop
metadata:
  type: feedback
---

| Rule | Applies when | Why (what went wrong) | Evidence | Seen |
|---|---|---|---|---|
| A price is formatted by `formatPrice`, never by string concatenation | a price is shown | two screens showed different currencies | #301, #302 | 2026-11-30, PROJ-40, #301; 2026-12-01, PROJ-40, #302 |
| A request that is superseded is cancelled or its answer ignored | a screen requests on input | a slow answer overwrote a newer one | `src/search.ts`, #281 | 2026-11-02, PROJ-31, #281 |
