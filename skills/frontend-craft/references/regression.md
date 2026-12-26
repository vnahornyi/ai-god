# Regression control in React and React Native

The method (consumers before the edit, silent breaks, what to verify and report) is `engineering` →
`references/change-safety.md`. This page holds what the UI adds.

## Finding consumers

```bash
rg -n "\bComponentName\b" -g '!*.snap'
rg -n "from ['\"].*path/to/module" -g '*.ts*'
```

More than about five consumers, or one in another feature, goes to the developer before the edit.

## What a search does not find

| Change | Also affects |
|---|---|
| Style token or theme value | every screen using it, invisibly to the compiler |
| Shared z-index, spacing scale, container height | layouts elsewhere |
| Navigation route name or params | deep links, push targets, analytics, the back stack |
| A new route param in a multi-step flow | every later step that rebuilds the URL: attribution dies at the first that does not forward it |
| Translation key rename | every locale file |
| Global provider or context value | everything below re-renders |
| Shared error or loading component | every screen that renders it |
| Native dependency version | peer dependencies and native modules |

## QA cases the UI adds

- The state matrix of each touched screen (`states-and-platform.md`): empty, error, offline, long content.
- A component that takes an id or route param that can change in place: open A, switch to B in the same instance; B
  shows its own state, and A's timers, badges and one-shot behaviour neither leak into B nor suppress it.
- Both platforms when anything platform-specific changed; dark mode; the largest system font.
