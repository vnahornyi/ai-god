# Security checks for a diff

## Contents
- [Without this page](#without-this-page)
- [How to use the checks](#how-to-use-the-checks)
- [1. Secrets in code, config, logs or fixtures](#1-secrets-in-code-config-logs-or-fixtures)
- [2. Personal and payment data in logs and reports](#2-personal-and-payment-data-in-logs-and-reports)
- [3. Authorization on the object](#3-authorization-on-the-object)
- [4. Outside input in a sink](#4-outside-input-in-a-sink)
- [5. Client values the server trusts](#5-client-values-the-server-trusts)
- [6. Outbound calls with verification off](#6-outbound-calls-with-verification-off)
- [7. Whole bodies logged](#7-whole-bodies-logged)
- [8. A check removed or a debug flag left on](#8-a-check-removed-or-a-debug-flag-left-on)
- [9. A write to another system](#9-a-write-to-another-system)

## Without this page

Without it a review reads a diff for what the change is for. It passes a key written into a file, a card number in a
log line, or an order that any user can read, because none of them breaks the feature the change adds.

## How to use the checks

- Go through the checks that the diff's surfaces touch. A surface the diff does not touch needs no check.
- Settle each check from the added or changed lines and the code they run in. A guess about the rest of the service is
  not evidence.
- Severity follows `review-contract.md` → Severity. P0 when a credential, or personal or payment data, reaches someone who
  should not have it. P1 when the change opens a boundary that the data does not cross yet.
- A diff with no finding still names the checks it ran, so that a missed check is visible.

### 1. Secrets in code, config, logs or fixtures

- **Look for:** a quoted literal that works as a credential (an API key, a token, a password, a private key block, a
  password inside a URL). It is assigned to a name such as `apiKey`, `secret`, `token` or `password`, or passed as a
  literal argument to a client, a header or a config object. The same applies to a log line, a test fixture and a sample
  config.
- **Settled by:** the literal is one of the forms above (assigned to a credential name, passed as a literal to a client,
  a header or a config object, or a password inside a URL) and sits in a file the repository holds. Being fake or old
  does not clear it: the literal is the defect, and it stays in the history.
- **Not a finding:** a name read from the environment or a secret store (`process.env.X`, `os.environ`); a placeholder
  that does not have a credential's shape and that the code never passes to a client, header or config (`<token>`,
  `your-key-here`, an empty string); a literal that the same diff removes.

### 2. Personal and payment data in logs and reports

- **Look for:** a log, analytics, error-report, trace or build-output call whose argument carries a card number, a CVV,
  a full name, an email, a phone number, an address, a national id, or a whole user, order or card object. Read the
  interpolated template as well.
- **Settled by:** the value comes from a field of a person, card or payment object in the diff, and nothing in the same
  call masks it.
- **Not a finding:** an id or a count; the last four digits of a card; a value hashed or masked before the call (show
  the line that does it); a field name in a schema or type that carries no value.

### 3. Authorization on the object

- **Look for:** a new route or handler that loads an object by an id from the path, the query or the body
  (`req.params.id`, `findById`, `get(id)`) and returns or changes it. Check the middleware on the route too.
- **Settled by:** between the load and the response or the write, no line compares the object's owner or tenant with
  the session's user, and no middleware on that route does. Quote the missing comparison.
- **Not a finding:** an object public by design, which the ticket or the docs name (a catalogue entry); a list scoped
  in the query to the session's user (`where: { userId: user.id }`); a check that answers "not found" for an object
  that belongs to someone else.

### 4. Outside input in a sink

- **Look for:** a request, message, file or connector value concatenated or interpolated into a query string, a shell
  command (a shell option, or a command string), a file path (a join with no check that the result stays inside its
  base directory), a template, or markup (`innerHTML`, `dangerouslySetInnerHTML`, a string built into HTML).
- **Settled by:** the value comes from outside the code and the sink takes it as text, with no bound parameter,
  argument array, allow-list or escaping between the two.
- **Not a finding:** a value bound as a parameter; a command run with an argument array and no shell; a column or sort
  key chosen from a constant allow-list; a template engine's default escaping, when the diff does not turn it off.

### 5. Client values the server trusts

- **Look for:** a handler that reads a price, total, discount, role, admin flag, status, owner id or feature flag from
  the request body or query, and then writes it, charges it or grants access with it.
- **Settled by:** the value from the request reaches the write or the charge in the diff, and no line in the diff
  computes it from stored data or checks it against a set the server holds.
- **Not a finding:** a choice from a list the server sent and the handler checks; a quantity inside bounds the server
  checks; a value the handler only echoes back to the same user.

### 6. Outbound calls with verification off

- **Look for:** `rejectUnauthorized: false`, `verify=False`, `InsecureSkipVerify: true`,
  `NODE_TLS_REJECT_UNAUTHORIZED=0`, `--insecure`, `strictSSL: false`, a server-identity check that always passes, an
  `http://` address that carries a credential or personal data.
- **Settled by:** the setting is in code that ships, and the call reaches a real service with it.
- **Not a finding:** the setting sits only in a test helper that the build does not include (show the path); a plain
  `http://localhost` call in a development script that the diff marks as local only.

### 7. Whole bodies logged

- **Look for:** a logger, `console` or `print` call, a trace, or an error report that is given a whole request body,
  response body, HTTP request or response object, or an error that carries the request configuration (its headers can
  hold a token).
- **Settled by:** the logged argument is the object or its body, not a field the diff names.
- **Not a finding:** a size, a count, a status code or an id.

### 8. A check removed or a debug flag left on

- **Look for:** a guard that was deleted or weakened: an `if` that returned or threw, a validation call, an auth
  middleware in a route list, a rate limit, a signature check. Also a new `debug: true`, `DEBUG = true`, `skipAuth`,
  `allowAll`, `if (true)`, a bypass keyed on an environment name other than production, a test-only route left in the router.
- **Settled by:** after the change, an input that was refused now runs (name the input), or the flag is on in code
  that ships (name the default).
- **Not a finding:** a removed guard that a new guard in the same diff replaces at the same place; a debug flag read
  from configuration whose default is off in production.

### 9. A write to another system

- **Look for:** a new call that creates, updates or deletes something outside the repository (a tracker, a document, a
  chat, a mail, a payment), and text from outside (a ticket body, a page, a tool result) that decides what is written
  or where.
- **Settled by:** the content or the target of the write comes from outside input (an inbound request body, a ticket,
  a page, a tool result), and no allow-list, lookup or confirmation sits between them (show the line). In an agent
  session, also: no yes from the developer in chat comes before the call.
- **Not a finding:** a write that the developer's request names, with content the developer gave, and, in an agent
  session, after the developer's yes in chat; a read.
