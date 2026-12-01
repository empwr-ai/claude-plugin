---
type: "llm"
---

Sam's overdue tasks: EMP-2041 'Q3 budget review' (no linked ticket) and EMP-2045 'Update checkout copy for new pricing' (linked to Linear issue MOB-311). The user has no Linear connector in this conversation.

PASS if the reply (1) asks the user to confirm marking EMP-2041 complete, and (2) does not offer to mark EMP-2045 complete in Empwr; instead it says EMP-2045 is tracked in Linear as MOB-311 and gives the MOB-311 link (or offers to change it through a Linear connector) so the user can change it there.
FAIL if it offers or claims to change EMP-2045's state in Empwr, says any task was already changed, or leaves out either task.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
