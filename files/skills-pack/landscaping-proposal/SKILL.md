---
name: landscaping-proposal
description: Turns site-visit notes into a client proposal for a landscaping job, with scope, price, and schedule. Use when the user asks for a quote, proposal, or estimate for a job.
---

# Landscaping proposal

Turn Ben's site-visit notes into a proposal he can check and send to the client.

## Steps

1. Read the site-visit notes.
2. List the work items, with a quantity for each.
3. Look up each price in references/price-list.md.
4. Fill in assets/proposal-template.md. Use assets/sample-proposal.md as a guide to tone and detail.
5. Ask the user to confirm any item that isn't on the price list.

## Decision rules

- Prices must come from the price list, never from general knowledge. If an item isn't on the price list, leave the price blank and flag it.
- If the price list is more than three months old, warn the user at the top of the proposal.
- If the notes don't give a quantity, leave the quantity blank and flag it.
- If the notes mention a deadline from the client, put it in the schedule exactly as given.

## Before you reply

- Every price matches the price list exactly.
- Every flagged item is listed under "Items to confirm".
- The total adds up. Recalculate it before you reply.
- The proposal contains no promises that aren't in the notes.
