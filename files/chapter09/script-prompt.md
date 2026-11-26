# Prompt for writing the script

Attach `tracker-export.csv` to the chat, then send:

```
I've attached a sample export from my task tracker. Write a short Python script for my weekly-status-update skill that cleans it up. It should:

1. Remove rows that are exact duplicates.
2. Convert every date to the format 2026-10-30.
3. Add a column called days_late, comparing the due date with today's date. Use 0 if the task isn't late or is done.
4. Save the result as a new file called cleaned-tasks.csv. Don't change the original file.

Don't use the internet. Then explain what the script does, one step at a time, in plain English for someone who doesn't program.
```

Then ask:

```
Which files does this script read, which files does it create or change, and does it use the internet?
```
