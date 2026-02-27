# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task7.py: a python program to read multiple databases to provide an employee appreciation based on said data

import pymysql
from pymongo import MongoClient
from datetime import date
from secrets import secrets

# Load credentials
db_user = secrets.get('DATABASE_USER', "root")
db_pass = secrets.get('DATABASE_PASSWORD', 'pass')

# MySQL connection
mysql_conn = pymysql.connect(
    host="localhost",
    user=secrets.get("DATABASE_USER", "root"),
    password=secrets.get("DATABASE_PASSWORD", "pass"),
    database="employees"
)
mysql_cursor = mysql_conn.cursor()

# MongoDB connection
mongo_client = MongoClient(secrets['MONGO_URI'])
mongo_db = mongo_client["employee_appreciation"]
bonuses_col = mongo_db["bonuses"]

# === Step 2: Seed Bonus Data into MongoDB (if not already done) ===
if bonuses_col.count_documents({}) == 0:
    bonuses_col.insert_many([
        { "yearsOfService": 1, "bonusAmount": 50 },
        { "yearsOfService": 5, "bonusAmount": 500 },
        { "yearsOfService": 10, "bonusAmount": 1000 },
        { "yearsOfService": 15, "bonusAmount": 1500 },
        { "yearsOfService": 20, "bonusAmount": 3000 },
        { "yearsOfService": 25, "bonusAmount": 4000 },
        { "yearsOfService": 30, "bonusAmount": 5000 },
        { "yearsOfService": 40, "bonusAmount": 6000 }
    ])

# === Step 3: Get Active Employees from MySQL ===
mysql_cursor.execute("""
    SELECT emp_no, first_name, last_name, hire_date
    FROM employees
    WHERE termination_date IS NULL
""")
employees = mysql_cursor.fetchall()

today = date.today()
appreciation_list = []

# === Step 4: Process Years of Service & Match Bonuses ===
for idx, (emp_no, first, last, hire_date) in enumerate(employees, start=1):
    years = today.year - hire_date.year
    if (today.month, today.day) < (hire_date.month, hire_date.day):
        years -= 1

    if years in [30, 40]:
        bonus_entry = bonuses_col.find_one({"yearsOfService": years})
        bonus_amount = bonus_entry["bonusAmount"] if bonus_entry else 0
        appreciation_list.append((f"{first} {last}", years, bonus_amount))

    # Print status every 5,000 employees
    if idx % 5000 == 0:
        print(f"Processed {idx:,} employees...")

print(f"\nFinished processing {len(employees):,} employees.")
print(f"Total employees eligible for bonus: {len(appreciation_list)}")

# === Step 5: Generate Report ===
print("=" * 50)
print("Employee Appreciation Report")
print("=" * 50)

if appreciation_list:
    for name, years, bonus in appreciation_list:
        print(f"{name:<25} {years} years - Bonus: ${bonus}")
else:
    print("No employees found with 30 or 40 years of service.")

print("=" * 50)

# === Step 6: Clean up connections ===
mysql_cursor.close()
mysql_conn.close()
mongo_client.close()