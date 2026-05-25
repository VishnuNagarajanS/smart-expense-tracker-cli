import json
def add_expense():
    title = input("Enter expense title: ")
    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Please enter valid amount")
        return
    new_expense = {
        "title": title,
        "amount": amount,
        "category":category
    }
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
    expenses.append(new_expense)
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)
    print("Expense Added Successfully")

def view_expenses():
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
    if len(expenses) == 0:
        print("No expenses found")
    else:
        print("\n===== All Expenses =====")
        for expense in expenses:
            print(f"{expense['title']} | {expense['category']} | ₹{expense['amount']}")

def delete_expense():
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
    if len(expenses) == 0:
        print("No expenses to delete")
    else:
        print("\n===== Expenses =====")
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. {expense['title']} | {expense['category']} | ₹{expense['amount']}")
        try:
            delete_index = int(input("Enter expense number to delete: "))
        except ValueError:
            print("Please enter valid number")
            return
        if delete_index >= 1 and delete_index <= len(expenses):
            removed_expense = expenses.pop(delete_index - 1)
            with open("expenses.json", "w") as file:
                json.dump(expenses, file, indent=4)
            print(f"{removed_expense['title']} deleted successfully")
        else:
            print("Invalid expense number")

def expense_report():
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print(f"\nTotal Expenses: ₹{total}")
    
def search_expense():
    inp=input("Enter the expense to be searched: ")
    with open("expenses.json","r") as file:
        expenses=json.load(file)
    if len(expenses) == 0:
        print("No expenses to Search")
        return
    found = False
    for expense in expenses:
        if inp.lower() in expense['title'].lower():
            print(f"{expense['title']} | "f"{expense['category']} | "f"₹{expense['amount']}")
            found = True
    if not found:
        print("Expense not found")

def category_report():
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
    if len(expenses) == 0:
        print("No expenses found")
        return
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount
    print("\n===== Category Report =====")
    for category, total in category_totals.items():
        print(f"{category} : ₹{total}")
        
def edit_expense():
    with open("expenses.json","r") as file:
        expenses=json.load(file)
    if len(expenses)==0:
        print("No expenses found")
        return
    print("\n===== Expenses =====")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. "f"{expense['title']} | "f"{expense['category']} | "f"₹{expense['amount']}")
    try:
        edit_index = int(input("Enter expense number to edit: "))
    except ValueError:
        print("Please enter valid number")
        return
    if edit_index < 1 or edit_index > len(expenses):
        print("Invalid expense number")
        return
    expense = expenses[edit_index - 1]
    new_title = input("Enter new title: ")
    new_category = input("Enter new category: ")
    try:
        new_amount = float(input("Enter new amount: "))
    except ValueError:
        print("Please enter valid amount")
        return
    expense["title"] = new_title
    expense["category"] = new_category
    expense["amount"] = new_amount
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)
    print("Expense updated successfully")
            