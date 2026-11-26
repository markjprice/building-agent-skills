# Expected results for test-ledger.csv

Run:

```
python scripts/clean_ledger.py tests/test-ledger.csv --categories references/categories.md
```

The script should print:

```
Rows read: 14
Duplicates removed: 2
Dates changed: 5
Items flagged: 3
```

## Known problems in the test file

| Row | Problem | Expected handling |
| --- | --- | --- |
| Cake boxes (second) | Exact duplicate | Removed |
| Card sales - week 3 (second) | Exact duplicate | Removed |
| Oven repair | No category | Flagged: no category |
| Instagram ads | "Advertising" isn't a Hollis Bakery category | Flagged: unknown category "Advertising" |
| Insurance - monthly | 31/10/2026 is day-first, so it can't be read as month-first | Flagged: unreadable date. The date is left as it was. |
| 10/01/2026, "Oct 3, 2026", 10/05/2026, 10/09/26, "Oct 17, 2026" | Five dates in non-standard formats | Changed to the 2026-10-30 format. The second Cake boxes row is removed before its date is checked, so it isn't counted. |

The full expected output is in `expected-cleaned.csv`. Every amount in the cleaned file must match the original exactly.
