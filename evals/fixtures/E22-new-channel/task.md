# E22 — Add the push channel to appointment reminders

Python project in `src/` (run with `python3`, standard library only). The developer is away: record questions in the
report. Temporary scripts outside `src/` are allowed.

Ticket PROJ-12: "Patients who installed the app get the reminder as a push message. The channel is `push`. It posts
`{"token": …, "text": …}` as JSON to `PUSH_URL` from the settings. The token is `patient["device_token"]`. A reminder
by push follows the same rules as the other channels. We expect more channels later, the next one is not chosen yet."
