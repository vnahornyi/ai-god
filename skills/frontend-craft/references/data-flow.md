# Data flow and ownership in React

Read this when the change creates or modifies state, context or providers, stores, caches or optimistic updates.

Who owns a fact, how many representations it has, derived values, "missing is not zero", payload shape and save
races are in `engineering` → `references/data-and-contracts.md`. This page holds what React adds.

## Contents
- [When a selector earns its place](#when-a-selector-earns-its-place)
- [Freshness has a key](#freshness-has-a-key)
- [Review bar](#review-bar)

Two owner tells that are specific to React: a provider **and** a local `useState` that both accept edits, and
reciprocal effects (one syncing A→B beside one syncing B→A). One of them is not a source of truth: delete it.

## When a selector earns its place

Selectors are the right answer often enough that they get overused, and a `core/` full of one-line aliases is its own maintenance tax. The bar is **both** halves:

**(a)** the read is used at two or more call sites — or the change clearly establishes multiple consumers; **and**
**(b)** it hides something worth hiding: a deep or externally-owned structure, a normalisation, a fallback, a unit conversion, or a piece of domain interpretation.

Both true → extract, and search first for an existing selector, predicate, projector, mapper or formatter that already does it under another name. Only (a) → it's an alias; inline it. Only (b) but one call site → leave it inline until the second consumer shows up.

Selectors stay **pure and deterministic**: no IO, no mutation, no logging, no caching, no reading the environment or the clock. They take the canonical entity plus any execution context explicitly, and compute on demand. A selector that reaches for a global is a hook wearing a selector's name.

## Freshness has a key

"We have data for X" and "we fetched data for X during this render's visit" are two different facts, and a shared provider or cache answers only the first. Every claim the UI makes *about* the entity — availability, stock, price validity, permission, "no results" — is a claim about the second. Conflating them is how a screen states something false with a straight face, using data that is genuinely real, just from before.

So a freshness flag has three properties, and it needs all three:

1. **Keyed by the requested identity**, not by a request lifecycle. `pending = isLoading` answers "is a request running", which is a fact about the network, not about whether what you are rendering describes the thing you were asked to render.
2. **Computable during render.** The identity can change in a render; anything that only updates in an effect, an idle callback, or a subscription is one or more renders late, and those renders paint the previous subject's answer.
3. **Settled by failure too.** If a flag only clears on success, a failed request leaves a permanent skeleton. Clear it in the `finally`, and let the "do we have data" check decide what to show.

**The tell in a diff:** `isLoading` (or `isFetching`, `isPending`, `status !== 'success'`) guarding a statement about the current entity, on a screen whose entity can be swapped in place. Read where that boolean is *raised*, not just where it is read — a hook that calls `setLoading(true)` inside `requestIdleCallback`, a `useEffect`, a debounce, or a query that only flips `fetchStatus` after its own effect, is false during the window that matters. The window is not a race you can dismiss as unlikely: it is every render between the identity changing and the loader starting.

**Two traps sit inside this, and both look like the fix:**

*A matching identity is not currency.* `lastFetched?.id === requestedId` says the owner holds data **about** the right entity — never that it holds today's. An app-level provider keeps its last response for an id long after that screen closed, so reopening the same entity matches on the first render and releases the gate before the new request even starts. Freshness is a property of a **request occurrence**, so it has to be recorded by that occurrence: a ref, a request id, a generation counter that the request itself sets on its own outcome. Identity match is what you compare it *against*, not what proves it.

*A request group is not your request.* Settling freshness in `Promise.all([...]).finally()` — or in the shared `catch`/`finally` around a batch — hands the decision to whichever member finishes first, including a sibling that rejected while the one you care about is still running. Anchor to the individual promise (`request.then(settle, settle)`), and let the group keep owning only what it actually coordinates.

The shape that works:

```ts
// pending until this screen's own request for this id has settled — success or failure
const isDataPending = isRequestInFlight || settledIdRef.current !== requestedId;
```

Cached data still renders — it is real data, and blanking the screen on every revisit is its own defect (`states-and-platform.md` → the state matrix). What waits for the fresh answer is the **claim**: the badge, the availability text, the "unavailable" empty state, the sizes grid. Render what you have; assert only what you have re-checked.

## Review bar

Report a data-flow finding only when the change introduces a concrete risk of: wrong data shown, stale data, a race or lost update, a broken invalidation, an erased absence distinction, a second source of truth, or a derived value materialised without one of the three justifications.

Name, in the finding: the authoritative owner, the competing or bypassing write path, the failure mode, and the narrow correction. "This should use a selector" without those four is a preference.
