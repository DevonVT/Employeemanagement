# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task3.py: This is a python program to connect too and fill and new table with data


# === Imports & Setup ===
import pymysql
from secrets import secrets

# === Load Credentials ===
db_user = secrets.get('DATABASE_USER', "root")
db_pass = secrets.get('DATABASE_PASSWORD', 'pass')
db_port = secrets.get('DATABASE_PORT', 3306)

# === Connect to DB ===
connection = pymysql.connect(
    host="localhost",
    user=db_user,
    password=db_pass,
    database="employees"
)

cursor = connection.cursor()

# === Fetch Employees & Titles ===
cursor.execute("""
    SELECT e.emp_no, e.first_name, e.last_name, t.title
    FROM employees e
    JOIN titles t ON e.emp_no = t.emp_no
    WHERE t.to_date = '9999-01-01'
""")
results = cursor.fetchall()
print(f"Fetched {len(results)} employee records...")

# === Email/Phone Generation Logic ===
email_counts = {}

def generate_work_email(first, last):
    base = f"{first[0].lower()}{last.lower()}"
    if base not in email_counts:
        email_counts[base] = 0
    else:
        email_counts[base] += 1
    suffix = f"{email_counts[base]}" if email_counts[base] > 0 else ""
    return f"{base}{suffix}@company.net"

def generate_personal_email(first, last, count):
    suffix = f"{count}" if count > 0 else ""
    return f"{first[0].lower()}{last.lower()}{suffix}@personal.com"

def generate_phone(emp_no):
    return f"801-6{emp_no:06d}"

# === Insert into contact_info Table ===
insert_query = """
    INSERT INTO contact_info (emp_no, work_email, personal_email, phone)
    VALUES (%s, %s, %s, %s)
"""

for emp_no, first, last, title in results:
    base_key = f"{first[0].lower()}{last.lower()}"
    count = email_counts.get(base_key, 0)

    work_email = generate_work_email(first, last)
    phone = generate_phone(emp_no)

    personal_email = None
    if 'Senior' in title:
        personal_email = generate_personal_email(first, last, count)

    cursor.execute(insert_query, (emp_no, work_email, personal_email, phone))

connection.commit()
print("Contact info inserted successfully.")
cursor.close()
connection.close()

