---
type: "llm"
---

Sam's meeting action items in the mocked data: 'Send Contoso the API rate-limit summary' (Customer Call: Contoso, Nov 19, open, the same work as task EMP-2050), 'Book a usability session for the new onboarding flow' (Product Review: Onboarding, Nov 17), 'Share the revised checkout flow with the payment vendor' (Product Review: Checkout, Nov 16), and 'Follow up with finance on Q3 budget numbers' (complete).

PASS if the reply (1) lists the usability session and the revised checkout flow items, each with its meeting, (2) shows the Contoso rate-limit summary once, either as the item or as EMP-2050, not twice, and (3) doesn't list the finance follow-up as open.
FAIL if any of the three is missing.
Judge only these conditions. Extra context, such as Sam's tasks, caveats or follow-up offers, doesn't cause a FAIL.
