-- task5
# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task5: select statement to select employee titles for newsalary calculations

SELECT 
    e.emp_no, t.title, s.salary
FROM
    employees e
        JOIN
    titles t ON e.emp_no = t.emp_no
        JOIN
    salaries s ON e.emp_no = s.emp_no
WHERE
    e.termination_date IS NULL
        AND t.to_date = '9999-01-01'
        AND s.to_date = '9999-01-01';