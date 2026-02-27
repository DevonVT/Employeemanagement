-- task7
# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task7: small query to calculate years of service

SELECT emp_no, first_name, last_name, hire_date
FROM employees
WHERE termination_date IS NULL