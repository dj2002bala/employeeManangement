from db import connect_db

def add_employee():

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    db = connect_db()
    cursor = db.cursor()

    query = """
    INSERT INTO employees
    (name, email, department, salary)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, email, department, salary)

    cursor.execute(query, values)
    db.commit()

    print("Employee Added Successfully!")

    cursor.close()
    db.close()

    # 2. View Employees

def view_employee():

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM employees"

    cursor.execute(query)

    records = cursor.fetchall()

    print("\n===== EMPLOYEE DETAILS =====")

    for row in records:
        print(row)

    cursor.close()
    db.close()

# 3. Update Employee

def update_employee():

    emp_id = int(input("Enter Employee ID: "))
    salary = int(input("Enter New Salary: "))

    db = connect_db()
    cursor = db.cursor()

    query = """
    UPDATE employees
    SET salary = %s
    WHERE id = %s
    """

    cursor.execute(query, (salary, emp_id))
    db.commit()

    if cursor.rowcount > 0:
        print("Employee Updated Successfully!")
    else:
        print("Employee ID Not Found!")

    cursor.close()
    db.close()


# 4. Delete Employee

def delete_employee():

    emp_id = int(input("Enter Employee ID: "))

    db = connect_db()
    cursor = db.cursor()

    query = "DELETE FROM employees WHERE id = %s"

    cursor.execute(query, (emp_id,))
    db.commit()

    if cursor.rowcount > 0:
        print("Employee Deleted Successfully!")
    else:
        print("Employee ID Not Found!")

    cursor.close()
    db.close()


# 5. Search Employee

def search_employee():

    emp_id = int(input("Enter Employee ID: "))

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM employees WHERE id = %s"

    cursor.execute(query, (emp_id,))

    record = cursor.fetchone()

    if record:
        print("Employee Details:", record)
    else:
        print("Employee Not Found!")

    cursor.close()
    db.close()
