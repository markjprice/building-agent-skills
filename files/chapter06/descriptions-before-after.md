# Priya's descriptions, before and after

## Before (weak)

```yaml
description: Helps write updates.
```

Problems:

- Too vague. "Updates" could mean a software update, a project update, or a newsletter.
- Says nothing about when to use it.
- Contains none of the words Priya types, such as "Friday update" or "status report".

## After (strong)

```yaml
description: Turns rough weekly notes into a short status update for a director, with Done, Next week, and Risks sections. Use when the user asks for a weekly update, status report, Friday summary, or progress report for their manager.
```

Why it works:

- **The input**: rough weekly notes.
- **The output**: a short update with named sections.
- **Trigger words**: weekly update, status report, Friday summary, progress report for their manager.
- **The audience**: a director, which keeps it from loading for other kinds of updates.

## After, with a "Don't use for..." clause

Use this version if you also install `monthly-board-report`, so the two skills don't compete:

```yaml
description: Turns rough weekly notes into a short status update for a director, with Done, Next week, and Risks sections. Use when the user asks for a weekly update, status report, Friday summary, or progress report for their manager. Don't use for monthly or quarterly reports.
```

## Where Priya found her trigger words

The last five times she asked for this task, Priya typed:

1. "write my weekly update for Dana"
2. "Weekly update from these notes, please"
3. "Same format as usual for Dana's update"
4. "can you do my Friday summary"
5. "status report for Dana from these notes"
