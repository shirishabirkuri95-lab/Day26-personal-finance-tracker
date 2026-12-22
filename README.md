# Day26-personal-finance-tracker

Personal Finance Tracker in Python - OOP + Flask REST API. Handles 70,000+ transactions, Library-style asset management, GET/POST APIs, CSV/JSON parsing, filtering & summary audit with timings.

## Features - Day 26
**Task 1 - OOP Library Management:**
- Transaction base class, Income / Expense child classes
- FinanceTracker manager with encapsulation, inheritance, polymorphism
- Handles 70,000 records

**Task 2 - Flask REST API:**
- GET / - Home
- GET /transactions?limit=100&category=Food - Get transactions
- GET /summary - Income, Expense, Balance, Category-wise
- POST /transactions - Add new transaction with raw JSON

## Setup - One Command Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_data.py
python app.py
