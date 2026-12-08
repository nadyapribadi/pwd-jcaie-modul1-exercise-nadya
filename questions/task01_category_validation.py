"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below

category = input("Please enter an expense category: ")

valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others"
]

if category in valid_categories:
    print("Category accepted.")
else:
    print("Invalid category!")