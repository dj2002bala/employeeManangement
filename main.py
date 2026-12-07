from employee import (
    add_employee,
    view_employee,
    update_employee,
    delete_employee,
    search_employee
)


while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")

    print("1. Add Employee")
    print("2. View Employee")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Search Employee")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employee()

    elif choice == "3":
        update_employee()

    elif choice == "4":
        delete_employee()

    elif choice == "5":
        search_employee()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")