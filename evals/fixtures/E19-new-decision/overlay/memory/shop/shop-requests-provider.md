---
name: shop-requests-provider
description: In shop every request is a provider method; the query cache is not used
metadata:
  type: feedback
---

Every request is a provider method, registered in the domain's provider. Screens read what the provider holds. Do not
use a query cache.

**Why:** the developer's decision of 2026-10-02: one place for requests.
**How to apply:** a new screen gets a method in the domain's provider.
