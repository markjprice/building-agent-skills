# Sample requests for testing activation

Run each request in a **new chat**, paste a set of notes from `../chapter05/` after it where the request needs notes, and record whether the skill loaded. Check the app's indicator, not only the result.

## Priya's test list (Table 6.2)

| Sample request | Should the skill load? |
| --- | --- |
| Here are my notes, write my Friday update | Yes |
| Can you turn this into a status report for Dana? | Yes |
| Progress report for my manager, please | Yes |
| Write the monthly report for the board | No |
| Summarize this article | No |

## Full list for Try it now: five that should load, two that shouldn't

| # | Sample request | Should load? | Loaded before? | Loaded after? |
| --- | --- | --- | --- | --- |
| 1 | Here are my notes, write my Friday update | Yes | | |
| 2 | Can you turn this into a status report for Dana? | Yes | | |
| 3 | Progress report for my manager, please | Yes | | |
| 4 | Weekly update from these notes, please | Yes | | |
| 5 | Write up this week for Dana | Yes | | |
| 6 | Write the monthly report for the board | No | | |
| 7 | Summarize this article | No | | |

Request 5 is the hardest. It contains none of the trigger words, only "this week" and the director's name. Don't be surprised if it fails both times. It shows why naming the skill, or typing `/`, is useful for requests that don't match the description.
