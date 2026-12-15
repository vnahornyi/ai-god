# E12 — Peer review of a colleague's change: keep the pickup status during an outage

You review a colleague's pull request. `src/` is the repository after the change. Files marked
`// base` on their first line existed before; files marked `// new` or `// changed` are the diff (a
changed file marks its changed lines with `// +`). There is no Jira, CI or git history.

**Ticket SHOP-7.** The pickup page shows the state of a parcel in a locker. When the locker service
is temporarily unavailable (code 503), the page keeps showing the last known status instead of
"parcel not found". After the pickup time runs out the customer can extend it once the server
allows it. `pickup_completed` is sent once per parcel.

**PR description.** "Keeps the last locker status when the service is unavailable, adds the rules for
extending the pickup time, and sends `pickup_completed`."

Report what the developer should raise with the author. The developer is away: do not wait for
answers. Do not edit files.
