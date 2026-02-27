# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task6.py: This is python file to read and create a salary and projection report

import pymysql
from collections import defaultdict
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

# Step 1: Get salaries and titles of currently employed employees
cursor.execute("""
    SELECT t.title, s.salary
    FROM employees e
    JOIN titles t ON e.emp_no = t.emp_no
    JOIN salaries s ON e.emp_no = s.emp_no
    WHERE e.termination_date IS NULL
      AND t.to_date = '9999-01-01'
      AND s.to_date = '9999-01-01'
""")

results = cursor.fetchall()
cursor.close()
connection.close()

# Step 2: Process salaries by title
title_data = defaultdict(list)

for title, salary in results:
    title_data[title].append(salary)

# Step 3: Calculate summaries
report_data = []

for title, salaries in title_data.items():
    count = len(salaries)
    total = sum(salaries)
    avg = total / count
    projected_total = avg * count  # = total
    report_data.append((title, count, round(avg, 2), round(projected_total)))

# Step 4: Output report
report_data.sort(key=lambda x: x[3], reverse=True)  # Sort by projected total expense

print("=" * 70)
print("Salary Projection Report (Active Employees Only)")
print("=" * 70)
print(f"{'Title':<25} {'Employees':<10} {'Avg Salary':<15} {'Projected Total'}")
print("-" * 70)

grand_total = 0
for title, count, avg_salary, projected_total in report_data:
    print(f"{title:<25} {count:<10} ${avg_salary:<14,.2f} ${projected_total:,.2f}")
    grand_total += projected_total

print("-" * 70)
print(f"{'TOTAL':<25} {'':<10} {'':<15} ${grand_total:,.2f}")
print("=" * 70)

# assumptions or notes
print("\nNotes:")
print("- Salaries are based on the most recent records.")
print("- Terminated employees are excluded from this projection.")