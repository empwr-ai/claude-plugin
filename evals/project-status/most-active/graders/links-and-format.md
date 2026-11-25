---
type: "llm"
---

PASS if the reply links to Empwr pages (URLs starting with https://app.empwr.ai/o/900001/) for the project or its tasks, and links WEB-142 to its ticket URL, and is a readable summary rather than raw JSON or a dump of every field.
FAIL if it has no Empwr links, or pastes raw JSON or tool output.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
