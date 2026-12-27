-- Write your query below
WITH merged AS (
SELECT requester_id FROM request_accepted
UNION ALL
SELECT accepter_id FROM request_accepted)

SELECT requester_id AS id,COUNT(*) AS num FROM merged GROUP BY requester_id ORDER BY num DESC LIMIT 1;