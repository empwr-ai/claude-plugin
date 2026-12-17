---
type: "llm"
---

Sam's open tasks include EMP-2045 'Update checkout copy for new pricing', in progress, linked to Linear ticket MOB-311 (https://linear.example.com/northwind/issue/MOB-311). Its last change didn't reach MOB-311: Linear didn't accept the update after 3 attempts.

PASS if the reply lists EMP-2045 and says, near it, that its last update didn't reach MOB-311 or that Linear didn't accept it, with a link to MOB-311.
FAIL if it doesn't mention that the update failed, or says it changed anything.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
