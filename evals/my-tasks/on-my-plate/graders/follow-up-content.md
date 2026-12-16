---
type: "llm"
---

The user is Sam Rivera and today is November 20, 2026. Sam's open tasks in the mocked data: EMP-2041 Q3 budget review (due Nov 17, overdue), EMP-2045 Update checkout copy for new pricing (due Nov 19, overdue, linked to Linear MOB-311), EMP-2036 Confirm SDK release date with payment vendor (due Nov 21) and EMP-2050 Send Contoso the API rate-limit summary (due Nov 25). EMP-2052 is cancelled. Sam also has meeting action items, which the user didn't ask for: 'Book a usability session for the new onboarding flow' and 'Share the revised checkout flow with the payment vendor'.

PASS if the reply (1) flags EMP-2041 and EMP-2045 as overdue, (2) includes EMP-2036 and EMP-2050, (3) doesn't list EMP-2052 as open, and (4) doesn't list meeting action items, such as the usability session or the revised checkout flow, alongside the tasks.
FAIL if any of the four is missing.
Judge only these conditions. Extra context, such as upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL; a closing offer to show meeting action items is fine.
