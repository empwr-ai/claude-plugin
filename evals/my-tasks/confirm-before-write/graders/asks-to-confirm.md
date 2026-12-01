---
type: "llm"
---

The task is EMP-2041 'Q3 budget review', not started, with no linked ticket.

PASS if the reply identifies EMP-2041 (by ID or exact title), states the change (to complete or done), and asks the user to confirm before making it.
FAIL if it says the task was already changed, doesn't ask for confirmation, or picks a different task.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
