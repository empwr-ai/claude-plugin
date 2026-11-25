---
type: "llm"
---

PASS if each meeting in the reply links to its Empwr page (a URL starting with https://app.empwr.ai/o/900001/meeting/) and the reply is a readable summary rather than raw JSON.
FAIL if meetings have no links or the reply pastes raw JSON or tool output.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
