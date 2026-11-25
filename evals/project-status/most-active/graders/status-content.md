---
type: "llm"
---

The user asked for the status of their most active project. In the mocked data that is Website Refresh, which is at risk: the checkout redesign slipped, Jira ticket WEB-142 is blocked on a payment vendor SDK update, the top risk is that the SDK may slip past December 1, and task EMP-2031 (legal sign-off on the cookie banner) was due November 18 and is overdue.

PASS if the reply (1) names Website Refresh, (2) says it is at risk or behind, (3) mentions the payment SDK risk, (4) names WEB-142 as blocked, and (5) mentions the overdue EMP-2031 legal sign-off task.
FAIL if any of the five is missing, if it reports a different project, or if it invents tickets, risks or tasks that aren't in the data.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
