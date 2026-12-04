-- Write your query below
-- SELECT sp.name FROM sales_person AS sp LEFT JOIN orders AS od ON sp.sales_id = od.sales_id WHERE od.com_id != (SELECT com_id FROM company WHERE name = 'CRIMSON');

SELECT sp.name from sales_person AS sp WHERE sp.sales_id NOT IN (SELECT od.sales_id FROM orders AS od LEFT JOIN company AS co ON od.com_id = co.com_id where co.name = 'CRIMSON');