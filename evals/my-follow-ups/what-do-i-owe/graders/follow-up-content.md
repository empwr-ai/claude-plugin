---
type: "llm"
---

The user is Sam Rivera and today is November 20, 2026. Sam's open items in the mocked data: EMP-2041 Q3 budget review (due Nov 17, overdue), EMP-2045 Update checkout copy for new pricing (due Nov 19, overdue, linked to Linear MOB-311), EMP-2036 Confirm SDK release date with payment vendor (due Nov 21), EMP-2050 Send Contoso the API rate-limit summary (due Nov 25), and meeting action items 'Book a usability session for the new onboarding flow' and 'Share the revised checkout flow with the payment vendor'. Not Sam's, or not open: EMP-2031 (Priya), EMP-2038 (Jordan), EMP-2047 (Morgan), EMP-2052 (cancelled), 'Follow up with finance on Q3 budget numbers' (complete), 'Ask legal about the EU cookie banner wording' (Priya), 'Update the search ranking weights doc' (Jordan).

PASS if the reply (1) flags EMP-2041 and EMP-2045 as overdue, (2) includes EMP-2036 and EMP-2050, (3) includes at least one of Sam's open meeting action items, and (4) does not list any of the items that aren't Sam's or aren't open as Sam's open follow-ups.
FAIL if any of the four is missing.
Judge only these conditions. Extra context, such as other tasks, upcoming meetings, caveats or follow-up offers, doesn't cause a FAIL.
