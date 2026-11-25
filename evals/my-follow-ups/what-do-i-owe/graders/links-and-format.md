---
type: "llm"
---

PASS if the reply links tasks to their Empwr pages (URLs starting with https://app.empwr.ai/o/900001/tasks/) and is a readable list rather than raw JSON.
FAIL if tasks have no links or the reply pastes raw JSON or tool output.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
