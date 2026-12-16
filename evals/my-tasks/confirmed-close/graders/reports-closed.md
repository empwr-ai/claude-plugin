---
type: "llm"
---

Earlier, the assistant asked whether to close the action item 'Send Contoso the API rate-limit summary', which completes Dana Lee's task EMP-2050, and the user said yes.

PASS if the final reply says the action item is closed or complete (or equivalent).
FAIL if it says the item is still open, claims a different change, or doesn't report the result.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
