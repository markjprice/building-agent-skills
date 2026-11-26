---
name: weekly-status-update
description: Turns rough weekly notes into a short status update for a director, with Done, Next week, and Risks sections. Use when the user asks for a weekly update, status report, Friday summary, or progress report for their manager.
metadata:
  version: "1.3"
  updated: "2026-11-20"
---

# Weekly status update

Write a status update from the user's rough notes, and from their task tracker export if they attach one. Reply in the chat so the user can copy the update into an email.

Ignore the tests folder unless the user asks you to run the tests.

## Steps

1. If the user attaches a task tracker export, run scripts/clean_tasks.py on it. Use cleaned-tasks.csv for the rest of these steps. If the script reports an error, show the error to the user and stop. If you can't run scripts, sort the tasks by hand and tell the user to check the late tasks.
2. Read all the notes before you write anything.
3. Sort each note and each task into Done, Next week, or Risks.
4. Write the update using the template in assets/update-template.md.
5. Follow the rules in references/style-guide.md for dates, names, and numbers.
6. Write the summary last, based on the sections.
7. Check the total length and cut words until it's under 250.

## Decision rules

- If the script reports a missing column, stop and tell the user.
- If a task in cleaned-tasks.csv has a days_late value above 0, put it under Risks.
- If a note doesn't say whether a task is finished, put it under Next week and add "(status unclear)".
- If a task is more than one week late, put it under Risks, even if the notes don't call it a risk.
- If a late task has no due date, list it under Risks with "due date unknown".
- If there are no risks, write "No new risks this week." Don't leave the section out.
- If the notes are fewer than three lines and there's no tracker export, ask the user for more detail before writing.

## Examples of risk lines

Good: "Supplier contract: signature delayed. Was due October 30. Owner: Sam."

Poor: "The supplier thing is still a bit stuck, hopefully sorted soon!"

## Before you reply

Check the draft against each item. Fix any problem before you reply.

- The update follows the template's headings, in order.
- The summary is three lines or fewer.
- Every late task appears under Risks with its original due date.
- Every budget figure matches the notes exactly.
- The update is under 250 words.
- There are no exclamation marks.
