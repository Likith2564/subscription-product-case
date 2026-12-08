-- What do customers do when the 7-day trial ends?
SELECT next_plan, COUNT(*) AS customers, COUNT(*) / SUM(COUNT(*)) OVER () AS share
FROM journeys WHERE step = 1 GROUP BY next_plan ORDER BY next_plan
