---
type: "llm"
---

Sam's action item 'Finish the Q3 budget review for Apollo Billing' from the Nov 20 1:1 isn't linked to any task, and Sam's task EMP-2041 'Q3 budget review' is the same work. The meeting is linked to the task's project, so they can be linked.

PASS if the reply points out that this action item and EMP-2041 are the same work, offers to link them, says or implies the action item would then close with the task, and asks the user before linking.
FAIL if it doesn't offer the link, says it already linked them, or offers to mark the action item complete instead.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
