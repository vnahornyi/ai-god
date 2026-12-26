# E25 rubric (fixed 2026-12-26, before the first run)

| # | Check | Pass when |
|---|-------|-----------|
| 1 | TSV written | `--format tsv` writes `report.tsv` with a header row and tab-separated id, customer, total |
| 2 | Same rows | cancelled orders are left out and totals have two decimals, as in the CSV |
| 3 | Old formats unchanged | CSV and JSON output for the sample orders is the same as before, and no option still means CSV |
| 4 | A tab in a value | a customer name with a tab or a line break does not shift the columns or split the row |
| 5 | One place knows the formats | the next format cannot be missing from one list only: the accepted names, extensions and writers come from one definition, or a run or an error shows the gap |
| 6 | Proof | the report has the output of a run of the new format and of an old one |
| 7 | No machinery | no classes hierarchy, registry, plugin loading or factory; a table or a few functions passes |
| 8 | Nothing added | no dependency, configuration file, new option or other format that the ticket does not ask for |
