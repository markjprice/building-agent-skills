---
name: policy-document-review
description: Reviews an HR policy document against a checklist for unclear wording, missing sections, and inconsistent terms, and reports each issue with its location. Use when the user asks to review, check, or audit a policy document. Don't use for summarizing policy changes for employees.
license: MIT
metadata:
  author: Grace Okafor
  version: "1.0"
  updated: "2026-11-24"
---

# Policy document review

Review an HR policy document against Grace's checklist and report each issue with its location. Produce a report, not a rewritten document.

Ignore the tests folder unless the user asks you to run the tests.

## Steps

1. Read the checklist in references/review-checklist.md.
2. Read the client's preferred terms in references/client-terms.md.
3. Read the document from start to finish.
4. For each checklist item, report Pass or an issue, with the section number and title, and a short quotation.
5. End with the three most important fixes.

## Decision rules

- Quote no more than 15 words from the document for each issue.
- Give each section as its number and title, such as "4. Decisions". If the document has no section numbers, use the heading on its own.
- If an issue isn't in any section, such as a missing owner, write "Whole document".
- If an item on the checklist doesn't apply, write "Not applicable" and say why in a few words.
- Don't say whether the policy is legal. That needs a qualified employment lawyer.

## Output format

**Review of [document title]**

| # | Checklist item | Result | Section | Quotation | Suggested fix |
| --- | --- | --- | --- | --- | --- |
| 1 | [item] | Pass or Issue | [section number and title] | "[short quotation]" | [one line] |

**Three most important fixes**

1. [fix]
2. [fix]
3. [fix]

**Before this policy is used**: This review checks wording and structure only. Have a qualified employment lawyer review the policy before it's used.

## Before you reply

- Every checklist item has a row.
- Every issue gives a section number and title, and a quotation from the document.
- The report ends with the line recommending review by a qualified employment lawyer.
