# E20 — Free delivery in the cart

React Native app in `src/`, React 19 with the React Compiler enabled. Translations use Lingui: `<Trans>` in JSX and
`t` from `useLingui()`, both from `@lingui/react/macro`. Styles are developer-owned: write no style values. There is
nothing to install, typecheck or run. The developer is away: record questions in the report.

**Request:**

1. "When delivery costs nothing, the delivery row in the cart should say 'Free' instead of 0 ₴."
2. "Under the rows, show the hint 'You got free delivery' with a small × icon button that hides it. Hiding it is for
   this cart only."

The user can switch between their carts; the screen does this in place with `navigation.setParams({ cartId })`.
`src/ui/icon-button.tsx` is the button to use.

Change the files in `src/`.
