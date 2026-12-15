---
type: "llm"
---

Sam said EMP-2045 'Update checkout copy for new pricing' is done. It's linked to Linear ticket MOB-311. update_task_state marked EMP-2045 complete and returned MOB-311 with a pending update.

PASS if the reply says EMP-2045 is complete and that MOB-311 is being updated or will be shortly.
FAIL if it asks for confirmation instead, tells Sam to change MOB-311 in Linear themselves, says MOB-311 has already been updated, or doesn't mention MOB-311.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
