# Testing — Jest and Testing Library

What to test, what to replace, how to read a harness and the smells are in `engineering` → `references/testing.md`.
This page holds what Jest, Testing Library and React Native add.

## Queries

Query by what the user sees. In order: `getByRole` with the accessible name, `getByLabelText`,
`getByPlaceholderText`, `getByText`, and `getByTestId` last. A `testID` added only for a test is a hint that the
element is not accessible.

```tsx
// brittle: reaches into the component
expect(wrapper.find('PriceLabel').props().discounted).toBe(true);
// the requirement
expect(screen.getByText('$8.00')).toBeVisible();
```

`getBy` throws when absent, `queryBy` returns null (for absence), `findBy` awaits.

## Async

Await what you care about (`findByText`, `waitFor` on its disappearance), never a fixed delay. Use `userEvent` where
the project has it.

## Replacing

- A composer with providers (`composition.md`) renders inside a fixture provider and needs no network mock.
- Network mocking at the client layer (MSW or the fetch layer); navigation, analytics and native SDKs through the
  project's existing facade.
- `jest.useFakeTimers` with a reset in `afterEach`.
- A changed shared `__mocks__` file is a change of shared code.

## Snapshots

Small snapshots of components whose point is markup or style. Never a screen, never dates or ids. A `.snap` in tens
of thousands of lines (theme × language × state) cannot be reviewed. A snapshot cannot prove the absence of what you
never rendered: a control hidden by a new condition needs an explicit `queryByText(...)` → `toBeNull()` case.

## React Native

`@testing-library/react-native` with the project's preset; `fireEvent.press` for presses; assert text and
accessibility labels, and styles only when the style is the requirement; native module mocks in the setup file.

## Harness traps

- Generated catalogs (i18n, icons, schema types) are ignored by git: a snapshot in the wrong language is stale
  output, not a failing test.
- A setup file that stubs `React.useEffect` for snapshots means no effect runs in any test: `waitFor` times out on
  zero calls and the "does nothing" test passes. The repo usually ships the escape hatch
  (`globalThis.useEffectSpy?.mockRestore()`).
- A `jest.mock` factory that destructures `useEffect` captures the stub that was installed then; hold the namespace
  and call through it.
