# Before and after: the steps

## Before

```
Write a summary and sort the notes into sections, making sure risks are highlighted and the whole thing is short.
```

## After

```
1. Read all the notes before you write anything.
2. Sort each note into Done, Next week, or Risks.
3. Write the three sections.
4. Write a summary of no more than three lines, based on the sections.
5. Check the total length and cut words until it's under 250.
```

In the first version, the AI writes the summary before it has sorted the notes, so the summary sometimes missed a risk.

## Testing each decision rule

| Decision rule | Test it with |
| --- | --- |
| Status unclear goes under Next week | `notes-supplier-delay.md` (the conference budget line) |
| More than a week late goes under Risks | `../chapter05/notes-week-3-late-task.md` |
| Copy budget figures exactly | Any notes file in `../chapter05/` |
| No risks: write "No new risks this week." | `../chapter05/notes-week-1.md` |
| Fewer than three lines: ask for more detail | `notes-too-thin.md` |
