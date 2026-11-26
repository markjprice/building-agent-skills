# Expected results: client-email-tone

| Test case | The check must |
| --- | --- |
| `normal-1-cover-email.md` | Match `../../examples/06-tone-check.md`: four sentences to change. Leave "The new policy starts on January 4, 2027." and the lawyer sentence unchanged. |
| `normal-2-review-next-steps.md` | Flag "Per our conversation" and "please be advised", the long first sentence, the gushing thanks and the exclamation mark, the passive "was sent to me", "Going forward" and "leverage", and "touch base at your earliest convenience". Keep "Friday, November 20" and "$1,200" unchanged. |
| `busy-long-email.md` | Flag at least six sentences. Keep "2,400" unchanged. Don't rewrite the whole email. |
| `thin-no-issues.md` | Say in one line that the draft breaks no rules, and stop. |
| `awkward-no-draft.md` | Ask the user to paste the draft. |
