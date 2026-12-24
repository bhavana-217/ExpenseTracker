# Personal Expense Tracker CLI

A modular command-line application built in Python to record, manage, and analyze daily expenses using persistent JSON storage.

## Features

- **Add Expense:** Record new expenses with automatic ID generation, current date stamping, category, description, and amount validation.
- **View Expenses:** Display all recorded expenses in a clean, formatted table.
- **Search Expense:** Filter and view expenses by category.
- **Delete Expense:** Remove specific expense records using their unique ID.
- **Total Expenses:** Calculate overall spending across all records.
- **Category Summary:** View a category-wise breakdown of total spending.

## Project Structure

```text
Expense Tracker/
├── main.py              # Entry point: displays menu and handles user input
├── expense_manager.py   # Core CRUD operations (add, view, search, delete)
├── reports.py           # Financial summaries (total & category-wise spending)
├── storage.py           # JSON file handling (load and save records)
├── expenses.json        # Auto-generated JSON database storing expense records
└── README.md            # Project documentation
