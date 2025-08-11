transactions = []  # Store all transactions
investments = []   # Store all investments

def add_transaction():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Rent, Salary, etc.): ")
    type_trans = input("Enter type (Income/Expense): ").strip().lower()
    amount = float(input("Enter amount: "))

    transactions.append({
        "date": date,
        "category": category,
        "type": type_trans,
        "amount": amount
    })
    print(" Transaction added successfully!")

def add_investment():
    date = input("Enter date (YYYY-MM-DD): ")
    inv_type = input("Enter investment type (SIP, Gold, Mutual Fund): ").strip().title()
    amount = float(input("Enter investment amount: "))

    investments.append({
        "date": date,
        "type": inv_type,
        "amount": amount
    })
    print(f" {inv_type} investment of ₹{amount} added successfully!")

def auto_salary_debit():
    salary_date = input("Enter salary date (YYYY-MM-DD): ")
    salary_amount = float(input("Enter total salary amount: "))
    savings_percent = float(input("Enter percentage to save automatically: "))

    savings_amount = (salary_amount * savings_percent) / 100
    transactions.append({
        "date": salary_date,
        "category": "Salary",
        "type": "income",
        "amount": salary_amount
    })
    investments.append({
        "date": salary_date,
        "type": "Savings Auto Debit",
        "amount": savings_amount
    })
    print(f" Auto-savings of ₹{savings_amount} recorded from salary!")

def show_summary():
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    total_investment = sum(i["amount"] for i in investments)
    balance = total_income - total_expense - total_investment

    print("\n Finance Summary:")
    print(f"Total Income     : ₹{total_income}")
    print(f"Total Expense    : ₹{total_expense}")
    print(f"Total Investment : ₹{total_investment}")
    print(f"Remaining Balance: ₹{balance}\n")

def view_transactions():
    print("\n All Transactions:")
    for t in transactions:
        print(f"{t['date']} - {t['category']} - {t['type'].title()} - ₹{t['amount']}")
    print()

def view_investments():
    print("\n All Investments:")
    for i in investments:
        print(f"{i['date']} - {i['type']} - ₹{i['amount']}")
    print()

while True:
    print("=== Personal Finance & Investment Tracker ===")
    print("1. Add Transaction")
    print("2. View All Transactions")
    print("3. Add Investment")
    print("4. View All Investments")
    print("5. Auto Salary Debit for Savings")
    print("6. Show Summary")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transactions()
    elif choice == "3":
        add_investment()
    elif choice == "4":
        view_investments()
    elif choice == "5":
        auto_salary_debit()
    elif choice == "6":
        show_summary()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
