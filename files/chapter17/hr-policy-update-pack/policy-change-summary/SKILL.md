---
name: policy-change-summary
description: Turns a list of agreed changes to an HR policy into a plain-English summary for employees, explaining what's changing, what it means for them, and when it starts. Use when the user asks for a change summary, an employee summary, or a plain-English explanation of policy changes. Don't use for reviewing a policy document.
license: MIT
metadata:
  author: Grace Okafor
  version: "1.0"
  updated: "2026-11-24"
---

# Policy change summary

Write a short, plain-English summary of agreed policy changes for the client's employees.

Ignore the tests folder unless the user asks you to run the tests.

## Steps

1. Read the list of agreed changes. Each change names a section of the policy by its number and title, such as "4. Decisions".
2. Read the client's preferred terms in references/client-terms.md.
3. Write the summary using assets/summary-template.md, with one entry for each agreed change, in section order.
4. For each change, say what's changing and what it means for the employee, in one or two sentences each.

## Decision rules

- Include only the changes the user lists as agreed. If the user pastes a review report, don't summarize issues that aren't on the agreed list.
- If a change has no section number or title, ask the user which section it belongs to.
- If the agreed changes don't give a start date, leave [start date] in place and tell the user.
- Copy every number, such as a notice period or a number of days, exactly.
- Don't say whether the policy is legal or give legal advice.

## Before you reply

- Every agreed change appears once, in section order.
- Every section is named by its number and title.
- Every term matches references/client-terms.md.
- Every sentence is under 25 words.
- The summary is under 400 words.
