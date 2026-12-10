-- Write your query below
WITH oranges AS (SELECT sale_date,sold_num FROM sales where fruit = 'oranges'),
apples AS (SELECT sale_date,sold_num FROM sales where fruit = 'apples')

SELECT DISTINCT sales.sale_date, (apples.sold_num - oranges.sold_num) AS diff FROM sales INNER JOIN apples ON sales.sale_date = apples.sale_date INNER JOIN oranges ON sales.sale_date = oranges.sale_date ORDER BY sales.sale_date ASC;
