# Hand-worked answer for tracker-export.csv

Work this out yourself before you look. The answer assumes **today is Friday, November 6, 2026**. If you run the script on a different day, the days_late numbers change. To get exactly this answer, ask the AI to run the script with `--today 2026-11-06`.

## What's messy in the export

- **10 rows**, including **2 exact duplicates**: the second T-102 row and the second T-104 row.
- **Dates in three formats**: `2026-10-27`, `10/23/2026`, and `Nov 9, 2026`.
- **Two words for finished**: `Done` and `Complete`.

## The right answer

8 rows remain after removing the duplicates.

| Task ID | Task | Status | Due date | days_late |
| --- | --- | --- | --- | --- |
| T-101 | Dashboard version 2 pilot launch | Done | 2026-10-27 | 0 |
| T-102 | Data migration test | In progress | 2026-10-23 | 14 |
| T-103 | UX contractor onboarding | Not started | 2026-11-09 | 0 |
| T-104 | Q1 forecast draft | In progress | 2026-11-13 | 0 |
| T-105 | Support team training | Complete | 2026-10-29 | 0 |
| T-106 | CSV export scoping | Not started | 2026-11-04 | 2 |
| T-107 | Supplier contract signature | In progress | 2026-10-30 | 7 |
| T-108 | Risk log review | Done | 2026-11-02 | 0 |

**Late tasks: 3** (T-102, T-106, and T-107).

## The trap

T-105 is finished, but its status is `Complete`, not `Done`. A script that only checks for "done" marks it **8 days late**. That's the mistake Priya found. `clean_tasks_first_draft.py` has this bug, so you can see it happen.

## Awkward inputs

| File | What the tested script should do |
| --- | --- |
| `awkward-inputs/empty-export.csv` | Stop with "Error: ... is empty". |
| `awkward-inputs/missing-date.csv` | Warn about T-202, leave its days_late blank, and save the other rows. |
| `awkward-inputs/missing-column.csv` | Stop with "Error: missing column "Due date"" and list the columns it found. |
