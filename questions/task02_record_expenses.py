"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

expenses = []

for i in range(5):
    print(f"Enter details for expense {i + 1}:")
    category = input("Category: ")
    amount = int(input("Amount (IDR): "))

    expense = {
        "category": category,
        "amount (IDR)": amount
    }
    expenses.append(expense)

print("\nRecorded Expenses:")
for expense in expenses:
    print(f"Category: {expense['category']}, Amount (IDR): {expense['amount']}")