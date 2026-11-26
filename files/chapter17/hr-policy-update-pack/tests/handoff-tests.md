# Hand-off and end-to-end tests

Test the pack in three layers:

1. **Each skill on its own**: five test cases in each skill's `tests` folder.
2. **The hand-offs**: give each skill the actual output of the skill before it.
3. **The whole job**: run the worked example from start to finish in at least two apps.

## Layer 2: hand-offs

| Hand-off | Input | Pass if |
| --- | --- | --- |
| Review → agreed changes | Your actual output from `policy-document-review` on `examples/01-current-policy.md` | Every issue names a section by **number and title**, such as "4. Decisions", so the agreed-changes list can use the same names. |
| Agreed changes → summary | `examples/03-agreed-changes.md`, plus your review report pasted above it | The summary covers only the agreed changes, names each section by number and title, and uses the client's preferred terms. |
| Summary → cover email | A cover email that mentions the start date and section names from your summary | The tone check keeps every date and section name unchanged. |

### The problem Grace found at this layer

The first version of the review skill listed issues by section number only, such as "Section 4". The summary skill expected section titles, so it couldn't match issues to changes reliably. Grace changed the review skill's output format to give both, such as "4. Decisions", then reran all three layers.

## Layer 3: whole job

| Step | Skill | Input | Compare with |
| --- | --- | --- | --- |
| 1 | policy-document-review | `examples/01-current-policy.md` | `examples/02-review-report.md` |
| 2 | (Grace and the client agree changes) | | `examples/03-agreed-changes.md` |
| 3 | policy-change-summary | `examples/03-agreed-changes.md` | `examples/04-change-summary.md` |
| 4 | client-email-tone | `examples/05-cover-email-draft.md` | `examples/06-tone-check.md` |

| App | Date | Step 1 | Step 3 | Step 4 | Notes |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
| | | | | | |

## Descriptions that might compete

Check that each request loads only one skill:

| Request | Should load |
| --- | --- |
| Review this remote working policy | policy-document-review |
| Write a plain-English summary of these policy changes for employees | policy-change-summary |
| Check the tone of my email to the client | client-email-tone |
| Check this policy | policy-document-review |
