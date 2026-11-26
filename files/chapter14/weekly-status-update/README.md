# weekly-status-update

Turns rough weekly notes into a short status update for a director, with Done, Next week, and Risks sections.

Tested in Claude and Grok on November 13, 2026.

## Before you use it

Replace references/style-guide.md with your own team's style rules.

## Who it's for

Team leads who send a weekly update to a director or manager.

## How to install it

Upload `weekly-status-update.zip` to your AI app. Follow your app's own instructions:

- Claude: https://support.claude.com/en/articles/12512180
- ChatGPT business plans: https://help.openai.com/en/articles/20001066
- Gemini: https://support.google.com/gemini?p=pn_skills

## How to use it

Start a new chat and send:

```
Here are my notes for this week. Turn them into my weekly status update.

[paste your notes]
```

You can also attach an export from your task tracker. The skill runs `scripts/clean_tasks.py` on it to remove duplicates, fix dates, and work out which tasks are late. The export needs columns called **Status** and **Due date**.

## What to change

| File | Change |
| --- | --- |
| `references/style-guide.md` | Your team's rules for dates, names, numbers, and wording. |
| `assets/update-template.md` | Your headings, if they differ. |
| `tests/` | Replace the test cases with invented notes that look like your team's notes. |
