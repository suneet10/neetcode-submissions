-- Write your query below

SELECT a.name FROM employee a INNER JOIN employee b ON a.id = b.manager_id GROUP BY a.id,a.name HAVING COUNT(a.id) >= 5;