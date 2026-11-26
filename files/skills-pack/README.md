# Skills pack: six skill patterns

These six skills go with *Chapter 11, A cookbook of skill patterns*. Each one follows the open Agent Skills standard, so you can upload it to any app that supports skills. Download the one closest to your work and adapt it, following *Adapting a pattern to your own work*.

| Pattern | Skill | Used by | Files | ZIP |
| --- | --- | --- | --- | --- |
| Style and tone checker | [client-email-tone](client-email-tone/) | Grace Okafor | `references/tone-guide.md` | [client-email-tone.zip](zips/client-email-tone.zip) |
| Report builder | [landscaping-proposal](landscaping-proposal/) | Ben Larsen | `references/price-list.md`, `assets/proposal-template.md`, `assets/sample-proposal.md` | [landscaping-proposal.zip](zips/landscaping-proposal.zip) |
| Meeting preparation | [client-meeting-brief](client-meeting-brief/) | Mei Tanaka | `assets/brief-template.md`, `references/client-priorities.md` | [client-meeting-brief.zip](zips/client-meeting-brief.zip) |
| Research brief | [market-research-brief](market-research-brief/) | Mei Tanaka | `assets/brief-template.md`, `references/trusted-sources.md` | [market-research-brief.zip](zips/market-research-brief.zip) |
| Data clean-up | [client-ledger-cleanup](client-ledger-cleanup/) | Carlos Mendoza | `scripts/clean_ledger.py`, `references/categories.md`, `tests/` | [client-ledger-cleanup.zip](zips/client-ledger-cleanup.zip) |
| Document reviewer | [policy-document-review](policy-document-review/) | Grace Okafor | `references/review-checklist.md`, `references/client-terms.md` | [policy-document-review.zip](zips/policy-document-review.zip) |

## Sample inputs

The [sample-inputs](sample-inputs/) folder has one invented input for each skill, so you can try each pattern before you adapt it:

| Skill | Sample input | What to look for |
| --- | --- | --- |
| client-email-tone | `draft-email.md` | Several sentences break the tone guide. The date and the $1,200 fee must not change. |
| landscaping-proposal | `site-visit-notes.md` | The boulders aren't on the price list, and the number of perennials is missing. Both should be flagged. |
| client-meeting-brief | `meeting-invitation.md`, `recent-emails.md`, `notes.md` | The emails give two different dates for the range review. The brief should show both and raise a question. |
| market-research-brief | `research-request.md` | Needs web search turned on. Every fact should have a link. |
| client-ledger-cleanup | `october-ledger.csv` | 2 duplicates, 5 dates to fix, and 3 flagged items. Needs an app that runs scripts. |
| policy-document-review | `remote-working-policy.md` | A fictional policy with inconsistent terms, vague time words, and a missing owner and review date. |

## Before you use a skill for real work

- Replace every reference file and template with your own invented or safe-to-share versions.
- Keep the safety rule from each pattern's **Watch out** box.
- Write five test cases and test the skill, as in *Chapter 10*.

All people, companies, prices, and figures in this pack are invented.
