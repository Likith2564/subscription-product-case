-- One row per plan a customer held, with the plan that came next.
-- Plans: 0 trial, 1 basic monthly, 2 pro monthly, 3 pro annual, 4 cancelled.
CREATE OR REPLACE VIEW journeys AS
SELECT customer_id, plan_id, start_date,
       ROW_NUMBER() OVER w AS step,
       LEAD(plan_id) OVER w AS next_plan,
       LEAD(start_date) OVER w AS next_date
FROM subscriptions
WINDOW w AS (PARTITION BY customer_id ORDER BY start_date, plan_id)
