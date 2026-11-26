---
name: weekly-job-list
description: Prepares Ben's Monday job list from this week's calendar, grouped by day, with addresses, crew, and materials to load. Use when the user asks for the weekly job list, this week's jobs, or the Monday list.
---

# Weekly job list

Prepare this week's job list from Ben's calendar so the crew knows where to go each day and what to load.

## Steps

1. Read this week's calendar, Monday to Saturday. Use the calendar connector if one is turned on. Otherwise, ask the user to paste or attach the calendar.
2. List each job under its day, in time order.
3. For each job, give the time, the client's first name, the address, the work, the crew, and the materials to load.
4. Write the list using assets/job-list-template.md.
5. Under "Check before Monday", list anything missing, such as a job with no address or no crew.

## Decision rules

- If a calendar entry isn't a job, such as a dentist appointment, leave it out.
- If two jobs overlap for the same crew, list both and add the clash to "Check before Monday".
- If the weather is mentioned in an entry, copy it exactly. Don't look up the forecast.

## Limits when running unattended

- Send the result only to the user. Never email, message, or post to anyone else.
- Don't delete, move, or overwrite any file. Save results as new files.
- Don't spend money or accept any terms.
- Don't create, change, or cancel calendar entries. Only read them.
- If anything is unclear, stop and send the user a question instead of guessing.

## Before you reply

- Every job in this week's calendar appears once.
- Every job has a time, an address, and a crew, or is listed under "Check before Monday".
- No customer has been contacted.
