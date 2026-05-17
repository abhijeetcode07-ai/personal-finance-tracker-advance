# 💰 Personal Finance Tracker

> A command-line finance tracker built with Python — log your income and expenses, track your balance, and view a full summary report. Built as part of CS50P Lecture 8 (Object-Oriented Programming).

---

## 🗂️ Project Structure

```
personal_finance_tracker.py
│
├── class Transaction          ← Parent class (base blueprint)
│   ├── class Income           ← Child: tracks income with source
│   └── class Expense          ← Child: tracks expenses with category
│
└── class FinanceTracker       ← Manages all transactions
    ├── add_details()          ← Add income or expense
    ├── total_income()         ← Sum of all income
    ├── total_expense()        ← Sum of all expenses
    ├── transaction_history()  ← Full history split by type
    └── transaction_summary()  ← Final report with net balance
```

---

## ⚙️ How It Works

```
┌─────────────────────────────────────────────────────┐
│                   Program Starts                    │
│                        │                            │
│          ┌─────────────▼─────────────┐              │
│          │  Enter: Income / Expense  │              │
│          │       or 'Done'           │              │
│          └──────────┬────────────────┘              │
│                     │                               │
│         ┌───────────┴───────────┐                   │
│         ▼                       ▼                   │
│    [ Income ]             [ Expense ]               │
│    • Amount               • Amount                  │
│    • Date (DD/MM/YYYY)    • Date (DD/MM/YYYY)       │
│    • Description          • Description             │
│    • Source               • Category                │
│         │                       │                   │
│         └───────────┬───────────┘                   │
│                     ▼                               │
│           Stored in FinanceTracker                  │
│                     │                               │
│         ┌───────────▼───────────┐                   │
│         │    Type 'Done'        │                   │
│         └───────────┬───────────┘                   │
│                     ▼                               │
│         ┌───────────────────────┐                   │
│         │   Summary Report      │                   │
│         │  • Total Income       │                   │
│         │  • Total Expenses     │                   │
│         │  • Net Balance        │                   │
│         │  • Full History       │                   │
│         └───────────────────────┘                   │
└─────────────────────────────────────────────────────┘
```

---

## 🚀 How to Run

Make sure you have Python 3 installed, then:

```bash
python personal_finance_tracker.py
```

---

## 📋 Sample Run

```
Enter the purpose Income/Expense (or done to finish) : Income
Enter the amount : 50000
Enter the date : 01/05/2025
Description about this income : Monthly salary credited
Source (like Salary/Freelance etc.) : Salary
Info added successfully !

Enter the purpose Income/Expense (or done to finish) : Expense
Enter the category (like food/transport etc.) : Food
Enter the date : 03/05/2025
Enter the amount : 800
Description about this expense : Dinner at restaurant
Info added successfully !

Enter the purpose Income/Expense (or done to finish) : Done

Total Income : 50000Rs
Total Expenses : 800Rs

+~~~~~ Transaction History ~~~~~+

+~~~~~ Income History ~~~~~+
50000Rs | Date : 01/05/2025 | Source : Salary | Description : Monthly salary credited

+~~~~~ Expense History ~~~~~+
Date : 03/05/2025 | 800Rs spent on Food for Dinner at restaurant

+~~~~~ Summary Report ~~~~~+
Total No. of Income related Transaction : 1
Total no. Expense related Transaction : 1
Net Transaction Amount : 49200Rs
```

---

## 🧠 OOP Concepts Used

| Concept | Where Used |
|---|---|
| `class` | `Transaction`, `Income`, `Expense`, `FinanceTracker` |
| `__init__` | Every class — sets up attributes on creation |
| `__str__` | `Transaction`, `Income`, `Expense` — clean printing |
| Inheritance | `Income` and `Expense` inherit from `Transaction` |
| `super().__init__()` | `Income` and `Expense` call parent constructor |
| Instance methods | `add_details()`, `total_income()`, `transaction_history()` etc. |
| Lists | `income_trans` and `expense_trans` store all objects |

---

## ✅ Features

- ➕ Add unlimited income and expense entries
- 📅 Date validation — enforces DD/MM/YYYY format using regex
- 📂 Separate history for income and expenses
- 🧮 Automatic total calculation
- 📊 Net balance shown in summary report (Income − Expenses)
- 🔁 Continuous input loop until user types `done`

---

## 🛤️ Built As Part Of

```
CS50P Learning Journey
└── Lecture 0 : Functions & Variables   ✅
└── Lecture 1 : Conditionals            ✅
└── Lecture 2 : Loops                   ✅
└── Lecture 3 : Exceptions              ✅
└── Lecture 4 : Libraries               ✅
└── Lecture 5 : Unit Tests              ✅
└── Lecture 6 : File I/O                ✅
└── Lecture 7 : Regular Expressions     ✅
└── Lecture 8 : OOP                     ✅  ← You are here
```

---

*Made with 💪 and a lot of debugging — CS50P 2025*
