-- Write your query below
SELECT users.name,
    SUM(CASE 
        WHEN distance is null THEN 0
        ELSE distance
        END) AS travelled_distance FROM rides RIGHT JOIN users ON rides.user_id = users.id GROUP BY users.id ORDER BY SUM(CASE 
        WHEN distance is null THEN 0
        ELSE distance
        END) DESC, users.name;