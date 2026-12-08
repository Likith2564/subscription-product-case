# Subscription Product Case: Where Should the Team Focus?

Foodie-Fi is a fictional video subscription service. Customers start with a 7-day trial,
then choose Basic ($9.90 a month), Pro ($19.90 a month) or Pro annual ($199 a year).

**Recommendation:** leave the trial alone. Test an earlier upgrade prompt for Basic
customers. The full proposal is in [PRODUCT_PROPOSAL.md](PRODUCT_PROPOSAL.md).

![Basic customers](output/basic_customers.png)

## What the data says (1,000 customers, sign-ups in 2020, data to April 2021)

1. **The trial is not the problem.** 90.8% of trial users move to a paid plan.
2. **Basic is a stepping stone.** 59.3% of Basic customers (324 of 546) later move straight to a
   Pro plan. Only 17.8% cancel directly from Basic.
3. **But they take time.** Half of the moves to Pro monthly happen after day 94. By day 60, only
   19.0% of Basic customers have upgraded.
4. **Nobody downgrades.** 112 customers cancelled from Pro monthly. None moved down to Basic.

## Limits

- This is made-up practice data, so the numbers describe no real business.
- There is no usage data. We can see what customers did, not why.
- Customers who upgrade early may simply be keener. Only an experiment can show that a prompt helps.

## Run it

1. Export the `subscriptions` table from the [case study page](https://8weeksqlchallenge.com/case-study-3/)
   to `data/subscriptions.csv`, with columns `customer_id,plan_id,start_date`.
2. `pip install -r requirements.txt`
3. `python analysis.py`

## Credit

Scenario and data: Case Study 3 of the [8 Week SQL Challenge](https://8weeksqlchallenge.com/) by Danny Ma.
The data is not copied here. The question, analysis and proposal are new and do not follow the
challenge's question list.
