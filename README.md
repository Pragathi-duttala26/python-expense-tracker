# python-expense-tracker
A Python expense tracker for recording daily expenses, organizing spending by category, and generating spending summaries.
# Python Expense Tracker

## Overview

A command-line Python application designed to help users record daily expenses, organize spending by category, and track their total spending.

## Features

- Record daily expenses with dates and descriptions.
- Organize expenses by category.
- View previously recorded expenses.
- Calculate total spending by category.
- Store expense records in a CSV file.

## Technologies Used

- Python 3
- CSV module
- Datetime module
- File handling
- Dictionaries and functions

## Installation and Usage

1. Clone the repository:

       git clone https://github.com/Pragathi-duttala26/python-expense-tracker.git

2. Open the project directory:

       cd python-expense-tracker

3. Run the application:

       python3 expense_tracker.py

No external packages are required.

## Example Output

    Personal Expense Tracker
    1. Add Expense
    2. View Expenses
    3. Spending Summary
    4. Exit

Example spending summary:

    Food: $25.00
    Transportation: $15.00
    Total: $40.00

## Data Storage

Expenses are stored locally in an expenses.csv file. Each record contains the date, category, amount, and description.

## Manual Testing

- Add an expense and verify it appears in the expense list.
- Add multiple expenses and check the spending summary.
- Enter an invalid menu option and check the response.
- Restart the application and verify previous expenses are retained.

## Future Improvements

- Input validation
- Monthly spending reports
- Budget limits
- Graphical user interface

## Development

Starter implementation and documentation developed with AI assistance.
