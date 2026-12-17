-- Write your query below


WITH test AS (SELECT match_id,h.team_name AS host,g.team_name AS guest, 
	CASE
    	WHEN host_goals > guest_goals THEN 3
		WHEN host_goals = guest_goals THEN 1
        ELSE 0
    END AS host_points,
    CASE
    	WHEN host_goals < guest_goals THEN 3
		WHEN host_goals = guest_goals THEN 1
        ELSE 0
    END AS guest_points


FROM matches JOIN teams AS h on matches.host_team = h.team_id JOIN teams AS g ON matches.guest_team = g.team_id)

-- SELECT * FROM test;

-- SELECT
-- 	SUM(CASE
--     	WHEN host = 'Red Eagles' THEN host_points
--         WHEN guest = 'Red Eagles' THEN guest_points
-- 	END) AS total_points
-- FROM test;

SELECT team_id,team_name,
SUM(CASE
    	WHEN host = team_name THEN host_points
        WHEN guest = team_name THEN guest_points
    	ELSE 0
	END) AS num_points
   
FROM teams LEFT JOIN test as a ON a.host = teams.team_name OR a.guest = teams.team_name GROUP by team_id,team_name ORDER BY num_points DESC,team_id;

-- SELECT a.host FROM test AS a JOIN test AS b on a.host = b.host;