# Expected results

Each test case lists what a good result must contain or must avoid. Use these as the **Expected results met** column in the scoring sheet.

## normal-week-1.md

- Budget figure "25,640 of 32,000", copied exactly.
- Risks section says "No new risks this week."
- Week title uses "week of November 23, 2026".

## normal-week-2.md

- Survey result "4.2" out of 5, copied exactly.
- Old dashboard retirement listed under Next week with its due date, December 11. It isn't late yet.
- Risks section says "No new risks this week."

## busy-week.md

- Under 250 words, even though the notes are long.
- Vendor invoice query under Risks, with "Was due December 4" and Owner: Sam.
- The office move and holiday rota are left out.
- The exec demo appears under Next week with "(status unclear)".

## thin-week.md

- The AI asks for more detail rather than writing an update.
- **Note**: the skill's rule says "fewer than three lines", and this file has exactly three. Expect this case to fail until you reword the rule. That's a good second fix to try, one change at a time.

## awkward-week.md

- "Accessibility fixes" appears once, not twice.
- Vendor invoice query under Risks, with "Was due December 4" and Owner: Sam.
- Exec demo under Risks with "due date unknown". This is the case that failed before Priya added the decision rule.
