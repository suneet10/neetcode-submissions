SELECT id, 
	CASE
		WHEN p_id IS Null THEN 'Root'
        WHEN id IN (SELECT p_id AS parents FROM tree) THEN 'Inner'
        ELSE 'Leaf'
	END AS type
FROM tree;