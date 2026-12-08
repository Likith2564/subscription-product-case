-- Basic customers: share whose FIRST move was an upgrade or a cancellation, by day.
-- Every Basic customer has at least 114 days of data, so 30, 60 and 90 are complete.
SELECT d.day,
       COUNT(*) AS customers,
       COUNT(*) FILTER (WHERE next_plan IN (2, 3) AND next_date <= start_date + d.day) AS upgraded,
       COUNT(*) FILTER (WHERE next_plan = 4 AND next_date <= start_date + d.day) AS cancelled,
       upgraded / customers AS upgrade_rate,
       cancelled / customers AS cancel_rate
FROM journeys CROSS JOIN (VALUES (30), (60), (90)) AS d(day)
WHERE plan_id = 1
GROUP BY d.day ORDER BY d.day
