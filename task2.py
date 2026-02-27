
# Code Written By Devon Van Tussenbrook
# Course: CS 3550
# Final Project task2.py: This is a basic python program to connect mysql and my programs


# from getpass import getpass
import pymysql
from secrets import secrets


secret_key = secrets.get('SECRET_KEY')
db_user = secrets.get('DATABASE_USER', "root")
db_pass = secrets.get('DATABASE_PASSWORD', 'pass')
db_port = secrets.get('DATABASE_PORT', 3306)

try:
    connection = pymysql.connect(
        host="localhost",
        user=db_user,
        password=db_pass,
        database='employees'
    )
    print("Connected:", connection)
except pymysql.MySQLError as e:
    print("Error:", e)