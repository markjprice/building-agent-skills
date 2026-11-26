FRONTMATTER: what the AI reads first
---
name: weekly-status-update
description: Turns rough weekly notes into a short status update for a director. Use when the user asks for a **weekly update**, **status report**, **Friday summary**, or **progress report for their manager**.
---
BODY: what the AI reads after it chooses this skill

# Weekly status update

Write a status update from the user's rough notes.   <-- One-line purpose, so the AI knows the goal before the steps.

## Steps

1. Read all the notes the user provides.   <-- Stops the AI from writing before it has seen everything.
2. Write a summary of no more than three lines.   <-- Dana reads the summary first, so it must be short.
3. Group the details under three headings: Done, Next week, and Risks.   <-- Gives every update the same shape.
4. Under Risks, include anything late or blocked. Give the original due date.   <-- Dana needs to see how late each item is.
5. Keep the whole update under 250 words.   <-- A number instead of "short", so every app reads it the same way.

## Tone

- Plain and factual.   <-- The update is for a director, not a newsletter.
- No exclamation marks.   <-- Priya's rule. Easy to check with yes or no.
- Use full sentences in the summary and short bullets elsewhere.   <-- Readable summary, quick-to-scan details.
