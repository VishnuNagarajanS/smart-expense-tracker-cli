from services.expense_manager import add_expense,view_expenses,delete_expense,expense_report,search_expense,category_report,edit_expense

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Edit Expense")
    print("5. Delete Expense")
    print("6. Expense Report")
    print("7. Category Report")
    print("8. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense();
    elif choice == "2":
        view_expenses();
    elif choice == "3":
        search_expense();
    elif choice=="4":
        edit_expense();
    elif choice=="5":
        delete_expense();
    elif choice == "6":
        expense_report();
    elif choice == "7":
        category_report();
    elif choice == "8":
        print("Exiting App...")
        break
    else:
        print("Invalid Choice")