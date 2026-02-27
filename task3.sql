-- task3
# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task3: This is my sql program with a select statement for eligible employees and creating a new table

select * from contact_info;

SELECT 
    e.emp_no, e.first_name, e.last_name, t.title
FROM
   employees e 
        JOIN
    titles t ON e.emp_no = t.emp_no
WHERE
    t.to_date = '9999-01-01'

;

drop table if exists contact_info;
CREATE TABLE contact_info (
    emp_no INT PRIMARY KEY,
    work_email VARCHAR(100) NOT NULL,
    personal_email VARCHAR(100),
    phone VARCHAR(20) NOT NULL,
    FOREIGN KEY (emp_no)
        REFERENCES employees (emp_no)
);

