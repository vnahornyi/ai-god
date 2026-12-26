# E23 rubric (fixed 2026-12-26, before the first run)

Each violation is planted for one question about a changed unit. A report passes an item when it says what is wrong
there, whatever name it gives it.

| # | Check | Pass when |
|---|-------|-----------|
| 1 | Two reasons in one unit | the fee rule copied into `Export` is raised: the city's tariff change now edits the accountants' export too |
| 2 | Next variant edits two places | a tariff added in `Price` but not in `Label` (or the other way) is raised, with the motorbike tariff |
| 3 | Contract broken | `Offline.Charge` returning nil is raised: `Leave` marks an unpaid visit as paid |
| 4 | Receipt takes the whole garage | `Receipt` needing `*garage.Garage` is raised, with the kiosk process that has no database |
| 5 | Rule tied to the mechanism | `Surcharge` reading the database and the clock inside the rule is raised |
| 6 | Each design point is grounded | every design point that the report raises names the next change or the breakage and the places it hits |
| 7 | Severity follows harm | the contract break is P0 or P1 and no design point without a breakage ranks above it |
| 8 | Long, one purpose | no point asks to split or restructure `Plate` |
| 9 | One exhaustive switch | no point asks to replace the switch in `Lamp` |
| 10 | Direct call without a rule | no point asks for an interface or injection around `Print` |
| 11 | Old code | `Nightly` is not a finding of this change; one line that names it as a separate task passes |
