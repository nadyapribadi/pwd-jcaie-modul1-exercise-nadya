"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

def show_expenses(expenses):
    for i, expense in enumerate(expenses, start=1):
        print(i, expense["category"], expense["amount"])


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


def highest_expense(expenses):
    highest = expenses[0]
    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest


show_expenses(expenses)

total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")

highest = highest_expense(expenses)
print(f"Highest Expense: {highest['category']} Rp{highest['amount']}")
