-- Write your query below
-- SELECT customer_number FROM orders WHERE customer_number = ();

SELECT customer_number FROM orders GROUP BY customer_number HAVING COUNT(order_number) = (SELECT COUNT(order_number) FROM orders GROUP BY customer_number ORDER BY COUNT(order_number) DESC LIMIT 1);