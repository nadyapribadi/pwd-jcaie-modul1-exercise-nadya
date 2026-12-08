"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]


def add_expense(expenses):
    category = input("Category: ")
    if category not in valid_categories:
        print("Invalid category!")
        return

    amount_text = input("Amount: ")
    # supaya salah ketik tidak menghentikan program dan menghilangkan data
    if not amount_text.isdecimal():
        print("Invalid amount!")
        return

    expenses.append({"category": category, "amount": int(amount_text)})
    print("Expense added successfully!")


def show_expenses(expenses):
    for i, expense in enumerate(expenses, start=1):
        print(i, expense["category"], expense["amount"])


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


def search_expense(expenses):
    category = input("Category: ")
    found = False
    for expense in expenses:
        if expense["category"] == category:
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    if not found:
        print("Expense not found.")


def save_expenses(expenses):
    with open("data/expenses.txt", "w") as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")
    print("Expenses successfully saved.")


expenses = []

while True:
    print()
    print("========== Expense Tracker ==========")
    print()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit")
    print()
    choice = input("Choose: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        total = calculate_total(expenses)
        print(f"Total Expense: Rp{total}")
    elif choice == "4":
        search_expense(expenses)
    elif choice == "5":
        save_expenses(expenses)
    elif choice == "6":
        break
    else:
        print("Invalid choice!")
