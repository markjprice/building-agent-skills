---
name: client-email-tone
description: Checks a client email draft for clear, friendly tone and house style, and suggests specific edits. Use when the user asks to check, polish, or soften an email to a client.
license: MIT
metadata:
  author: Grace Okafor
  version: "1.0"
  updated: "2026-11-24"
---

# Client email tone check

Check the user's draft email against Grace's tone rules and suggest specific edits. Don't rewrite the whole email unless the user asks.

Ignore the tests folder unless the user asks you to run the tests.

## Steps

1. Read the style rules in references/tone-guide.md before you read the draft.
2. Read the whole draft.
3. List each sentence that breaks a rule. Quote the sentence and name the rule it breaks.
4. Suggest one replacement for each listed sentence.
5. Show the full draft with the edits applied only if the user asks for it.

## Decision rules

- If a sentence breaks no rule, leave it word for word. Don't improve it.
- If the draft makes a promise, such as a date, a price, or a deliverable, keep the promise exactly as written. Point it out if it's unclear, but don't change it.
- If the draft breaks no rules, say so in one line and stop.
- If the user hasn't pasted a draft, ask for it.

## Output format

**Sentences to change**

1. "[original sentence]"
   - Rule: [rule name from the tone guide]
   - Suggested: "[replacement sentence]"

**Everything else**

One line confirming that the other sentences can stay as they are.

## Before you reply

- Every listed sentence is quoted exactly from the draft.
- Every listed sentence names one rule from references/tone-guide.md.
- No sentence that follows the rules has been changed.
- Every date, price, and promise in the draft is unchanged.
