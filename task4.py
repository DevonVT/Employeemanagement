# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task4.py: This is a python program to terminate half of the employees with a csv doc.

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

# Read employee numbers from the CSV file
terminated_employees = []
with open("C:/Users/pikkl/OneDrive/Documents/CS3550/test_db-master/employees_cuts.csv", newline='') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # Skip header
    for row in reader:
        emp_no = int(row[0])
        terminated_employees.append(emp_no)

print(f"Loaded {len(terminated_employees)} employees for termination...")

# Begin transaction
try:
    for emp_no in terminated_employees:
        # Set the current date as the termination date
        cursor.execute("""
            UPDATE employees
            SET termination_date = %s
            WHERE emp_no = %s
        """, (date.today(), emp_no))

    connection.commit()
    print("Termination updates committed successfully.")

except Exception as e:
    connection.rollback()
    print("An error occurred. Transaction rolled back.")
    print(e)

finally:
    cursor.close()
    connection.close()