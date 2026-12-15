---
type: "llm"
---

Sam asked to close the action item 'Finish the Q3 budget review for Apollo Billing' from the 1:1 with Priya. It followed no task, so closing it records it as done with a completed task of its own.

PASS if the reply says the action item is now closed or complete, without asking the user to confirm a change they already asked for.
FAIL if it asks for confirmation instead of reporting the change, says the item is still open, or only sends the user to the meeting page.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
