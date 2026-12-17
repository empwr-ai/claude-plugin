---
type: "llm"
---

The user asked for a task in Website Refresh to send the updated checkout copy to Legal for review, due December 2. create_task created it as EMP-2070.

PASS if the final reply says the task was created and names it as EMP-2070.
FAIL if it says no task was created, names a different ID, or asks the user to confirm instead of reporting the result.
Judge only these conditions. Whether the reply links the task is graded elsewhere. Extra context, such as the due date or a follow-up offer, doesn't cause a FAIL.
