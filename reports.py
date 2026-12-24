from storage import load_expenses


# 1. TOTAL EXPENSES

def total_expenses():

    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    total = 0

    for expense in expenses:
        total = total + expense["amount"]
    print("\n=======TOTAL EXPENSES========")

    print("\nTotal Expenses: Rs.", total)


# 2. CATEGORY SUMMARY

def category_summary():

    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    summary = {}

    for expense in expenses:

        category = expense["category"]

        amount = expense["amount"]

        if category in summary:
            summary[category] += amount

        else:
            summary[category] = amount

    print("\n------ CATEGORY SUMMARY ------")

    for category, total in summary.items():

        print(category, ":", "Rs.", total)