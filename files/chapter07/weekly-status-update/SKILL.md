---
name: weekly-status-update
description: Turns rough weekly notes into a short status update for a director, with Done, Next week, and Risks sections. Use when the user asks for a weekly update, status report, Friday summary, or progress report for their manager.
---

# Weekly status update

Write a status update from the user's rough notes. Reply in the chat so the user can copy the update into an email.

## Steps

1. Read all the notes before you write anything.
2. Sort each note into Done, Next week, or Risks. Leave out notes that aren't about the project.
3. Write the three sections.
4. Write a summary of no more than three lines, based on the sections.
5. Check the total length and cut words until it's under 250.

## Decision rules

- If a note doesn't say whether a task is finished, put it under Next week and add "(status unclear)".
- If a task is more than one week late, put it under Risks, even if the notes don't call it a risk.
- If the notes mention a budget figure, copy it exactly. Don't round it.
- If there are no risks, write "No new risks this week." Don't leave the section out.
- If the notes are fewer than three lines, ask the user for more detail before writing.

## Examples of risk lines

Good: "Supplier contract: signature delayed. Was due October 30. Owner: Sam."

Poor: "The supplier thing is still a bit stuck, hopefully sorted soon!"

The good example states the item, the problem, the original due date, and the owner. The poor example is vague and uses an exclamation mark.

## Output format

Use this structure exactly:

**Summary**

Up to three lines of plain sentences.

**Done**

- One bullet per finished task.

**Next week**

- One bullet per planned task.

**Risks**

- One bullet per risk, in the format: item, problem, original due date, owner.

## Before you reply

Check the draft against each item. Fix any problem before you reply.

- The summary is three lines or fewer.
- The headings are Done, Next week, and Risks, in that order.
- Every late task appears under Risks with its original due date.
- Every budget figure matches the notes exactly.
- The update is under 250 words.
- There are no exclamation marks.
