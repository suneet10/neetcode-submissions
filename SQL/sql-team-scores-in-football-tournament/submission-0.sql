-- Write your query below
SELECT team_id,team_name,
	SUM(CASE
    	WHEN team_id = host_team and host_goals > guest_goals THEN 3
        WHEN team_id = host_team and host_goals < guest_goals THEN 0
		WHEN team_id = host_team and host_goals = guest_goals THEN 1
        WHEN team_id = guest_team and host_goals > guest_goals THEN 0
        WHEN team_id = guest_team and host_goals < guest_goals THEN 3
        WHEN team_id = guest_team and host_goals = guest_goals THEN 1
        ELSE 0
    END) AS num_points
    FROM teams LEFT JOIN matches ON teams.team_id = matches.host_team OR teams.team_id = matches.guest_team GROUP BY team_name,team_id ORDER BY num_points DESC,team_id ASC; 