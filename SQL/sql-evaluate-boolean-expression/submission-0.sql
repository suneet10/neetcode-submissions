-- Write your query below
SELECT left_operand,operator,right_operand,
	CASE
    	WHEN operator = '=' AND a.value = b.value THEN 'true'
        WHEN operator = '=' AND a.value != b.value THEN 'false'
        WHEN operator = '>' AND a.value > b.value THEN 'true'
        WHEN operator = '>' AND a.value <= b.value THEN 'false'
        WHEN operator = '<' AND a.value < b.value THEN 'true'
        WHEN operator = '<' AND a.value >= b.value THEN 'false'
        END AS value
FROM expressions INNER JOIN variables AS a ON left_operand = a.name INNER JOIN variables AS b ON right_operand = b.name;