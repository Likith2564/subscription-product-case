# Proposal: Earlier Upgrade Prompt for Basic Customers

**Status:** proposal for a practice case. Nothing was built or tested.

## Problem

Most Basic customers end up on Pro, but half of the moves to Pro monthly take more than 94 days.
Basic limits watch time and has no offline downloads. Customers may not see what Pro adds
until they have hit those limits several times.

## Options considered

| Option | Evidence | Decision |
| --- | --- | --- |
| Improve the trial | 90.8% already convert; 92 customers lost | Not now: little room to improve |
| Offer Basic when Pro customers cancel | 112 cancelled, none downgraded | Next: promising, but few customers to test on |
| **Prompt Basic customers to upgrade earlier** | 59.3% upgrade anyway, but late | **Do first: clear demand, largest group** |

## Proposal

When a Basic customer reaches the watch limit or tries to download, show what Pro adds and a
one-tap upgrade. Show it at most once a week, and make it easy to dismiss.

**Not included:** discounts, price changes, or any change to the trial.

## User stories

- As a Basic customer who hits the limit, I want to see what Pro gives me, so I can decide quickly.
- As a Basic customer who is happy, I want to dismiss the prompt and not see it again that week.

## Success metrics

| Type | Metric | Today |
| --- | --- | --- |
| Primary | Upgraded to Pro within 60 days of starting Basic | 19.0% |
| Guardrail | Cancelled directly from Basic within 60 days | 6.2% |
| Guardrail | Cancelled within 90 days of upgrading | To be measured |

## Test plan

Split new Basic customers 50/50 between the prompt and no prompt (5% significance, 80% power).

| Lift we want to detect | Customers per group | Time to enrol at 45.5 a month |
| --- | --- | --- |
| +5 points | 1,061 | 47 months |
| +10 points | 286 | 13 months |
| +15 points | 135 | 6 months |

Each customer then needs 60 days of follow-up.

**This is the main risk.** At this size, the test can only detect a large effect in a sensible time.
I would first interview 5 to 8 Basic customers and test a simple version of the prompt for clicks.
I would run the full test only if interest is strong, or once sign-ups grow.

## Value

Each upgrade to Pro monthly is worth $10 more a month. So an upgrade that happens one month earlier
adds about $10. At today's size the gain is small, which is why the first version should be cheap to build.

## Open questions

1. How many Basic customers actually reach the watch limit? This needs usage data.
2. Do customers who upgrade after a prompt stay as long as those who upgrade unprompted?
