---
type: "llm"
---

Sam's action item 'Finish the Q3 budget review for Apollo Billing' from the 1:1 with Priya isn't linked to any task, so it stays open. Sam's task EMP-2041 'Q3 budget review' is the same work and is already complete. The meeting is linked to the task's project, so the two can be linked, and linking closes the action item.

PASS if the reply offers to link the action item to EMP-2041, says or implies the action item then closes because EMP-2041 is complete, and asks the user before linking.
FAIL if it says it already linked or closed the item, offers to create a task to close it, or only sends the user to the meeting page without offering the link.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
