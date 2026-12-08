-- From each paid plan, what is the next move, and when?
-- A blank next_plan means still on that plan when the data ends.
SELECT plan_id, next_plan, COUNT(*) AS customers,
       COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY plan_id) AS share,
       MEDIAN(next_date - start_date) AS median_days
FROM journeys WHERE plan_id IN (1, 2, 3)
GROUP BY plan_id, next_plan ORDER BY plan_id, next_plan
