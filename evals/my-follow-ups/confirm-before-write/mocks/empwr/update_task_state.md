---
type: fixed
expect:
  taskId: "number"
  state: ["notStarted", "inProgress", "complete"]
---

{"task": {"id": {{input.taskId}}, "organizationId": 900001, "state": "{{input.state}}", "resolvedAt": null}}
