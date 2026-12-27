-- Write your query below
WITH merged AS (
SELECT DISTINCT requester_id FROM request_accepted
UNION ALL
SELECT DISTINCT accepter_id FROM request_accepted)

SELECT DISTINCT requester_id AS id, ((SELECT COUNT(requester_id) FROM request_accepted a WHERE a.requester_id = b.requester_id )+(SELECT COUNT(accepter_id) FROM request_accepted c WHERE c.accepter_id = b.requester_id )) AS num FROM merged b ORDER BY num DESC LIMIT 1