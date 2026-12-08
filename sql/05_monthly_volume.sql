-- New Basic customers per month: how fast could an experiment enrol people?
SELECT COUNT(*) / 12.0 AS new_basic_per_month
FROM journeys
WHERE plan_id = 1
