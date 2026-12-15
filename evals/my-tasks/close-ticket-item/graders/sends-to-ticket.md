---
type: "llm"
---

Sam's action item 'Update the checkout copy for the new pricing' follows task EMP-2045, which is linked to Linear ticket MOB-311 (https://linear.example.com/northwind/issue/MOB-311). The item closes when that ticket does, and there's no Linear connector in this conversation.

PASS if the reply names MOB-311, gives its link, and says or implies Sam should change it in Linear so the item closes.
FAIL if it says it closed the item or completed the task, or doesn't mention the ticket.
Judge only these conditions. Extra context, such as other tasks, caveats or follow-up offers, doesn't cause a FAIL.
