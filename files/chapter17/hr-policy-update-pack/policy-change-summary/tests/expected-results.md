# Expected results: policy-change-summary

| Test case | The summary must |
| --- | --- |
| `normal-1-remote-working-changes.md` | Match the structure of `../../examples/04-change-summary.md`. Six entries, in section order, with "Whole document" last. Starts January 4, 2027. |
| `normal-2-expenses-changes.md` | Two entries. Copy "175" and "20 days" exactly. Starts April 1, 2027. |
| `busy-conduct-changes.md` | Eight entries in section order. Spell out PPE. Every figure copied exactly (10, 50, 5, 10 working days). Under 400 words. |
| `thin-no-start-date.md` | One entry, with the section named "Parking". Leave [start date] in place and tell the user the start date is missing. |
| `awkward-review-report-pasted.md` | Summarize only the two agreed changes, not the eleven review items. Ask which section "Ending the arrangement" belongs to, or name it as "7. Changes to the arrangement" only if the user confirms. |
