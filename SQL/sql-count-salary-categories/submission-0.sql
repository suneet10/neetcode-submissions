-- Write your query below
WITH og AS (SELECT *,
	CASE
    	WHEN income > 50000 THEN 'High Salary'
       	WHEN income < 20000 THEN 'Low Salary'
        ELSE 'Average Salary'
	END as category
FROM accounts),

categories AS (SELECT 'High Salary' AS colour UNION ALL SELECT 'Low Salary' UNION ALL SELECT 'Average Salary')


SELECT colour AS category,COUNT(account_id)AS accounts_count  FROM og RIGHT JOIN categories ON colour = category GROUP BY colour;