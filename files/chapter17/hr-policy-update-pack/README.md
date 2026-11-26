# HR policy update pack

Three skills that take an HR policy from review to a plain-English summary for employees and a polished cover email to the client. Built by Grace Okafor, HR consultant.

**Who it's for**: HR consultants and People teams who update policies for clients or their own company.

**Tested in**: Claude and Grok, November 24, 2026.

## The three skills, in the order you use them

1. **policy-document-review**: Reviews the current policy against a checklist and reports each issue with its section number, title, and a short quotation.
2. **policy-change-summary**: Turns the agreed changes into a plain-English summary for employees.
3. **client-email-tone**: Checks the cover email to the client for clear, friendly tone.

Each skill works on its own too. Install only the ones you need.

## How to install

Each skill folder is complete on its own. Upload each one separately, as a ZIP file of the folder, following your app's instructions:

- Claude: https://support.claude.com/en/articles/12512180
- ChatGPT business plans: https://help.openai.com/en/articles/20001066
- Gemini: https://support.google.com/gemini?p=pn_skills

## What to customize first

| File | Change |
| --- | --- |
| `policy-document-review/references/review-checklist.md` | Your own review checklist. |
| `policy-document-review/references/client-terms.md` and `policy-change-summary/references/client-terms.md` | Your client's preferred terms. **These two files are copies. Update them together.** |
| `client-email-tone/references/tone-guide.md` | Your own tone rules. |

## Worked example

The `examples` folder follows one invented job from start to finish, for the fictional Harbor & Pine Furniture Co.:

| File | What it is |
| --- | --- |
| `01-current-policy.md` | The current Remote Working Policy, with problems to find. |
| `02-review-report.md` | What policy-document-review produced. |
| `03-agreed-changes.md` | The changes Grace and the client agreed after the review. |
| `04-change-summary.md` | What policy-change-summary produced from the agreed changes. |
| `05-cover-email-draft.md` | Grace's first draft of the cover email. |
| `06-tone-check.md` | What client-email-tone produced from the draft. |

## Testing

- Each skill has five test cases and expected results in its own `tests` folder.
- `tests/handoff-tests.md` covers the hand-offs between skills and the whole job from start to finish.

## Important

These skills check wording and structure. They don't tell you whether a policy is legal. Have a qualified employment lawyer review every policy before it's used.

## License

MIT. See `LICENSE.txt`.
