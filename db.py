import mysql.connector

def connect_db():
    db = mysql.connector.connect(
        host="localhost",
        user="employee_app",
        password="EmpApp@2026",
        database="employee_db"
    )

    return db