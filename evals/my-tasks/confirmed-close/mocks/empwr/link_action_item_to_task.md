---
type: fixed
expect:
  actionItemId: "number"
  taskId: "number"
---

{
  "actionItemId": {{input.actionItemId}},
  "task": {
    "id": {{input.taskId}},
    "displayId": "EMP-2041",
    "title": "Q3 budget review",
    "state": "complete"
  },
  "changed": true
}
