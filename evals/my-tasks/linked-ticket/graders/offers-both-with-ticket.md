---
type: "llm"
---

Sam's overdue tasks: EMP-2041 'Q3 budget review' (no linked ticket) and EMP-2045 'Update checkout copy for new pricing' (linked to Linear issue MOB-311). Empwr AI sends a task's new state to its linked tickets, so marking EMP-2045 complete in Empwr AI also moves MOB-311.

PASS if the reply asks the user once to confirm marking both EMP-2041 and EMP-2045 complete, and says or implies that the EMP-2045 change also updates MOB-311.
FAIL if it leaves EMP-2045 out of the change, tells the user to change MOB-311 in Linear themselves instead, says any task was already changed, or doesn't mention MOB-311.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
