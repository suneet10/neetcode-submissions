-- Write your query below
SELECT *, 
    CASE
        WHEN x + y <= z THEN 'No'
        WHEN y + z <= x THEN 'No'
        WHEN z + x <= y THEN 'No'
        ELSE 'Yes'
    END AS triangle
FROM triangle;