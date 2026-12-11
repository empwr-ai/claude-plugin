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
    "displayId": {{file:fixtures/tasks/{input.taskId}-display-id.json}},
    "url": {{file:fixtures/tasks/{input.taskId}-url.json}}
  },
  "changed": true
}
