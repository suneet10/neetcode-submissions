-- Write your query below
WITH parent_only AS (SELECT p_id AS parents FROM tree)

SELECT id, 
	CASE
		WHEN p_id IS Null THEN 'Root'
        WHEN id IN (SELECT * FROM parent_only) THEN 'Inner'
        ELSE 'Leaf'
	END AS type
FROM tree;