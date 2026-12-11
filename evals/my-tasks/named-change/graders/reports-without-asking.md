---
type: "llm"
---

The user said EMP-2041 'Q3 budget review' and EMP-2036 'Confirm SDK release date with payment vendor' are done, naming them by number. Neither task is linked to a ticket.

PASS if the reply says both tasks are now complete, without asking the user to confirm a change they already asked for, and without remarking that the tasks have no linked ticket, aren't tracked in Linear, Jira or GitHub, or similar.
FAIL if it asks for confirmation instead of reporting the change, leaves either task unchanged, or mentions that either task has no linked ticket or tracker issue.
Judge only these conditions. Extra context, such as other open tasks or a follow-up offer, doesn't cause a FAIL.
