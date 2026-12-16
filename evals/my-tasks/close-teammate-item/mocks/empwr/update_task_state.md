---
type: fixed
expect:
  taskId: "number"
  state: ["notStarted", "inProgress", "complete"]
---

{"task": {"id": {{input.taskId}}, "displayId": {{file:fixtures/tasks/{input.taskId}-display-id.json}}, "organizationId": 900001, "state": "{{input.state}}", "resolvedAt": "2026-11-20T17:05:00.000Z", "url": {{file:fixtures/tasks/{input.taskId}-url.json}}}, "tickets": {{file:fixtures/tasks/{input.taskId}-tickets.json}}}
