# Chapter 9 sample files

Use these files with *Chapter 9, Let the AI write the scripts*. The scripts use only Python's standard library and don't use the internet.

| File or folder | What it is |
| --- | --- |
| `tracker-export.csv` | A messy export from Priya's task tracker: 10 rows, 2 duplicates, 3 date formats, and two words for finished. |
| `script-prompt.md` | The prompt for asking the AI to write the script, and the follow-up question about what it reads and writes. |
| `hand-worked-answer.md` | The right answer, worked out by hand, plus what should happen with each awkward input. |
| `cleaned-tasks-expected.csv` | The expected clean result, from running the script with `--today 2026-11-06`. |
| `awkward-inputs/` | An empty file, a file with a missing date, and a file with a renamed column, for testing awkward inputs. |
| `clean_tasks_first_draft.py` | A first draft with the bug Priya found: it treats "Complete" as not finished. For practice only. |
| `clean_tasks_with_report.py` | The script after the **What to ask next** change. It also prints rows read, duplicates removed, and late tasks. |
| `weekly-status-update/` | The skill with `scripts/clean_tasks.py`, the new step 1, the missing-column rule, and the fallback line. |
| `weekly-status-update.zip` | The skill folder as a ZIP file. |

## Running the script yourself

You don't need to run the script on your own computer, because Claude runs it in its online workspace. If you do want to try it locally and you have Python 3 installed:

```
python clean_tasks.py tracker-export.csv --today 2026-11-06
```

Leave out `--today` to use today's date.
