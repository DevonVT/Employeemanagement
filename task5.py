# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task5.py: This is python program to access the database and increment salaries based on job title

import pymysql
import csv
from datetime import date
from secrets import secrets

# Load credentials
db_user = secrets.get('DATABASE_USER', "root")
db_pass = secrets.get('DATABASE_PASSWORD', 'pass')

# Connect to the MySQL database
connection = pymysql.connect(
    host="localhost",
    user=db_user,
    password=db_pass,
    database="employees"
)
cursor = connection.cursor()

raises = {
    "Assistant Engineer": 0.05,
    "Engineer": 0.075,
    "Manager": 0.10,
    "Senior Engineer": 0.07,
    "Senior Staff": 0.065,
    "Staff": 0.05,
    "Technique Leader": 0.08
}

# Step 1: Retrieve active employees with current title and salary
cursor.execute("""
    SELECT e.emp_no, t.title, s.salary
    FROM employees e
    JOIN titles t ON e.emp_no = t.emp_no
    JOIN salaries s ON e.emp_no = s.emp_no
    WHERE e.termination_date IS NULL
      AND t.to_date = '9999-01-01'
      AND s.to_date = '9999-01-01'
""")

results = cursor.fetchall()
print(f"Processing {len(results)} active employees for salary updates...")

today = date.today()

# Step 2: Apply raises and insert updated salary records
updated_count = 0

try:
    for emp_no, title, current_salary in results:
        if title not in raises:
            continue  # Skip if the title isn't in the raise map

        raise_pct = raises[title]
        new_salary = int(round(current_salary * (1 + raise_pct)))

        # 1. End current salary record
        cursor.execute("""
            UPDATE salaries
            SET to_date = %s
            WHERE emp_no = %s AND to_date = '9999-01-01'
        """, (today, emp_no))

        # 2. Insert new salary record
        cursor.execute("""
            INSERT INTO salaries (emp_no, salary, from_date, to_date)
            VALUES (%s, %s, %s, '9999-01-01')
        """, (emp_no, new_salary, today))

        updated_count += 1

    connection.commit()
    print(f"Salaries updated for {updated_count} employees.")

except Exception as e:
    connection.rollback()
    print("Error occurred, rollback performed.")
    print(e)

finally:
    cursor.close()
    connection.close()