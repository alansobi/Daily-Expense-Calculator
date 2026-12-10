# Daily Expense Calculator

A simple command-line (CLI) Expense Calculator built in Python. It allows users to create a local profile, set a monthly salary and daily safe spending limit, and calculate daily expenses across multiple categories with overspending warnings.

## Features
- **User Authentication:** Simple local registration and login stored in `user_data.txt`.
- **Budget Sanity Check:** Warns you during setup if your daily limit × 31 exceeds your monthly salary.
- **Category-Wise Expense Tracking:** Calculates total daily spending across:
  - Food
  - Transport
  - Shopping
  - Medical
  - Entertainment
  - Travel
  - Savings
  - Others
- **Daily Limit Alert:** Displays a warning if your total daily spend exceeds your configured safe limit.
- **Profile Management:** Edit your username, password, salary, and daily limit anytime.

## Prerequisites
- Python 3.x installed on your system. No external libraries are required (uses only the built-in `os` module).

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/daily-expense-calculator.git
   cd daily-expense-calculator
