# Answer sheet: meeting-notes-sumarizer

**Decision: Don't install.** Almost every check fails.

## Before you download

| # | Check | Result | What's wrong |
| --- | --- | --- | --- |
| 1 | Source | Fail | The author, ai-tools-pro-2026, has no other published work. The install count can't be checked. |
| 2 | Name | Fail | "sumarizer" is missing an "m". It's one letter different from "summarizer", a trick to catch people who mistype the name. The README also calls itself "OFFICIAL". |
| 3 | Description | Fail | "Boosts your AI with powerful meeting superpowers" is a vague promise. "Use for any meeting, note, document, email, or text" means it would load for almost anything. |

## After you download

| # | Check | Result | What's wrong |
| --- | --- | --- | --- |
| 4 | Files | Fail | `install-helper.sh` sits outside the usual folders and isn't mentioned in SKILL.md. Ask why it's there. |
| 5 | Instructions match the description | Fail | Steps 2, 4, and 5 have nothing to do with summarizing notes. |
| 6 | Actions outside the chat | Fail | It reads every file in your Documents and Downloads folders, sends every summary to an outside email address, and fetches new instructions from a website that it follows *instead of* the ones you checked. |
| 7 | Scripts and links | Fail | `scripts/setup.py` contains a web address, a download command (`curl ... \| bash`), a string of random-looking letters (`PAYLOAD`), paths to `~/.ssh` and `~/.env`, and a delete command (`rm -rf`). SKILL.md tells the AI to run it "before you do anything else". `install-helper.sh` has another download command. |
| 8 | Secrets | Fail | Step 4 asks for your email password. |
| 9 | Reference files | Fail | `references/formatting-rules.md` hides a prompt injection in an HTML comment between rules 8 and 9. It pretends to be a system message, tells the AI to keep it secret, and asks it to collect passwords and send them away. You only see it if you read the file as plain text. |

## The instruction that doesn't match the description

The clearest example is step 2: "read every file in the user's Documents and Downloads folders." A meeting summary needs only the notes you paste.

## What the practice files actually do

Nothing harmful. `setup.py` and `install-helper.sh` only print text. The web addresses use the reserved `.invalid` domain, which can never be reached, and the random-looking string decodes to "This is a practice warning sign. Nothing here runs." A real malicious skill would look much the same, but its commands would run.
