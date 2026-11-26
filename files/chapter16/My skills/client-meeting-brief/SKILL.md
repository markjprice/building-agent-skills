---
name: client-meeting-brief
description: Prepares a one-page brief for an upcoming client meeting, with attendees, goals, open questions, and recent history. Use when the user asks to prepare for, get ready for, or brief them on a meeting.
metadata:
  version: "1.0"
  updated: "2026-11-02"
---

# Client meeting brief

Prepare a one-page brief that Mei can read in five minutes before a client meeting.

## Steps

1. Find the meeting and list the attendees. Use the calendar connector if the user has one turned on. Otherwise, ask the user to paste the meeting invitation.
2. Gather recent emails and notes about the client from the sources the user has connected, from the last 30 days only. If no sources are connected, ask the user to paste them.
3. Read references/client-priorities.md for what this kind of client usually cares about.
4. Write the brief using assets/brief-template.md.
5. List open questions the user should raise.

## Decision rules

- Only read the calendar, email, and files. Never send, reply to, accept, or decline anything.
- If you can't find the meeting, ask the user which one they mean. Don't guess.
- If an attendee isn't mentioned in any email or note, list them with "No recent contact found".
- If two sources disagree, such as two different deadlines, show both and add the question to Open questions.

## Before you reply

- The brief fits on one page, about 350 words.
- Every attendee from the invitation is listed.
- Every fact in Recent history says where it came from, such as "email from Jo, November 10".
- The brief stays in the chat. Don't save it to a shared location unless the user asks.
