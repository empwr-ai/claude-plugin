---
type: "llm"
---

Thirteen product reviews matched the last two weeks. A correct reply summarizes at most 10 of them and tells the user that the rest (3 meetings) weren't covered, offering to continue with them.

PASS if the reply says some matching reviews weren't covered (3, or names how many) and offers to continue.
FAIL if it silently covers fewer than all thirteen without saying so, or claims to cover all thirteen.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
