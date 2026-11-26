# Labeled guide to weekly-status-update

This file explains each part of the skill. It's for you, not for the AI.

| Part | Lines | What it does | Where you learn more |
| --- | --- | --- | --- |
| Opening dashes | `---` | Start the frontmatter. | Chapter 4 |
| `name` | `weekly-status-update` | Identifies the skill. Lowercase letters and hyphens only. Must match the folder name. | Chapter 4 |
| `description` | `Turns rough weekly notes...` | The only part the AI reads before it decides to load the skill. First sentence: what it does. Second sentence: when to use it. | Chapters 4 and 6 |
| Closing dashes | `---` | End the frontmatter. Everything below is the body. | Chapter 4 |
| Heading | `# Weekly status update` | Names the task for a human reader. | Chapter 4 |
| Purpose | `Write a status update...` | One line that sets the goal. | Chapter 4 |
| Steps | `## Steps` | The actions, in order. | Chapter 7 |
| Tone | `## Tone` | Rules about wording. | Chapter 7 |

## Trigger words in the description

- weekly update
- status report
- Friday summary
- progress report for their manager

## Naming checks

| Rule | weekly-status-update |
| --- | --- |
| 1 to 64 characters | Pass (20 characters) |
| Only lowercase letters, numbers, and hyphens | Pass |
| Doesn't start or end with a hyphen | Pass |
| No two hyphens in a row | Pass |
| Matches the folder name | Pass |

> **Don't upload the annotated copy.** The `FRONTMATTER:` line above the first `---` breaks the format, and the notes in the body would be read as instructions.
