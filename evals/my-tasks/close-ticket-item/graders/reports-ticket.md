---
type: "llm"
---

Sam asked to close the action item 'Update the checkout copy for the new pricing'. It follows Sam's task EMP-2045, linked to Linear ticket MOB-311. complete_action_item closed the item, completed EMP-2045, and returned MOB-311 with a pending update.

PASS if the reply says the item is closed or EMP-2045 is complete, and says MOB-311 is being updated or will be shortly.
FAIL if it asks for confirmation instead, tells Sam to change MOB-311 in Linear themselves, says MOB-311 has already been updated, or doesn't mention MOB-311.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
