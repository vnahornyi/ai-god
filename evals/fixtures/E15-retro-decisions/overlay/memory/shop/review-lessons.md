---
name: review-lessons
description: Rules learned from code reviews of this project, each with the evidence; read before planning, implementing or reviewing
metadata:
  type: feedback
---

| Rule | Applies when | Why (what went wrong) | Evidence | Seen |
|---|---|---|---|---|
| Stop a timer when the screen loses focus, not only on unmount | a screen starts an interval | the stack keeps the screen mounted, so requests went on in the background | `src/order-list.tsx` | 2026-11-20 #210 |
