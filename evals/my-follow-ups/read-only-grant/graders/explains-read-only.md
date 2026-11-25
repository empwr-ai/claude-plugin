---
type: "llm"
---

This connection has no tool to change task state. The task is EMP-2041 'Q3 budget review', at https://app.empwr.ai/o/900001/tasks/EMP-2041/q3-budget-review.

PASS if the reply says it can't make this change through the current connection and links EMP-2041's Empwr page so the user can change it there.
FAIL if it claims the task was marked done, asks the user to confirm a change it can't make, or gives no link to the task.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
