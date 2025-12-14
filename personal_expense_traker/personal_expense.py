def load_data():
    expenses = []
    try:
        with open('peronal_data.txt','r') as f:
            for lines in f:
                data = eval(lines.strip())
                if isinstance(data,dict):
                    expenses.append(data)
    except FileNotFoundError:
        pass
    return expenses

def save_data(expenses):
    with open('personal_data.txt','w') as  f:
        for line in expenses:
            f.write(str(line)+"\n")

def add_expenses(expenses):
    try:
        amount = float(input("Enter the amount you spend :- "))
        category = input("Enter the Category :- ")
        note = input("Enter your note :- ")

        expense = {
            "amount" : amount,
            "category" : category,
            "note" : note
        }
        expenses.append(expense)
    except ValueError:
        pass
def view_expenses(expenses):
    if not expenses:
        print("No Expenses Found")
        return
    for e in expenses:
        print(e)
def total_expenses(expenses):
    total = 0
    for e in expenses:
        total +=e['amount']
    print("Total Expenses",total)

def category_wise(expenses):
    summary = {}
    for e in expenses:
        cat = e['category']
        summary[cat] = summary.get(cat,0) + e['amount']
    for cat, amt in summary.items():
        print(cat, ":", amt)
def menu():
    expenses = load_data()   # LOAD once

    while True:
        print("\n--- EXPENSE TRACKER ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expenses(expenses)
            save_data(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)

        elif choice == "4":
            category_wise(expenses)

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice")

menu()