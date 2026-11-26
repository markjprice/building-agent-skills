---
name: client-ledger-cleanup
description: Cleans up a client's monthly transaction spreadsheet by removing duplicates, fixing date formats, and flagging uncategorized items, then summarizes the changes. Use when the user asks to clean, tidy, or prepare a client spreadsheet or ledger.
---

# Client ledger clean-up

Clean up a client's monthly transaction file with a script, then write a short note about what changed. Carlos checks every figure before it goes to the client.

Ignore the tests folder unless the user asks you to run the tests.

## Steps

1. Run scripts/clean_ledger.py on the file the user names. Pass references/categories.md with the --categories option.
2. The script saves the result as a new file ending in -cleaned.csv. Never change the original file.
3. Write a summary of rows removed, dates changed, and items flagged, using the numbers the script prints.
4. List every flagged row, with its date, description, amount, and the reason it was flagged.

## Decision rules

- If the script reports an error, show the error to the user and stop. Don't clean the file by hand.
- If you can't run scripts, stop and tell the user. Financial data must be exact, so don't do this job by hand.
- Never change an amount. If an amount looks wrong, flag it.
- If the user names a client whose categories aren't in references/categories.md, ask for the category list.

## Limits when running unattended

- Send the result only to the user. Never email, message, or post to anyone else.
- Don't delete, move, or overwrite any file. Save results as new files.
- Don't spend money or accept any terms.
- If anything is unclear, stop and send the user a question instead of guessing.

## Before you reply

- The original file is unchanged.
- The summary numbers match what the script printed.
- Every flagged row is listed.
- The reply ends with: "Please check these figures before you send them to the client."
