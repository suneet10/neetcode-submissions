--Write Query Here
SELECT (SELECT salary FROM employee WHERE salary != (SELECT salary FROM employee ORDER BY salary DESC LIMIT 1)ORDER BY salary DESC LIMIT 1) AS second_highest_salary;