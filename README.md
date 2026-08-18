# Expense Tracker – Intern Crowd Week 3 & Week 4 Project

[![GitHub Repository](https://img.shields.io/badge/GitHub-Mali--Swathi%2Fexpense--tracker-blue?logo=github)](https://github.com/Mali-Swathi/expense-tracker)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-Flask-green.svg)](https://flask.palletsprojects.com/)
[![Database](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)](https://www.sqlite.org/)

A complete, beginner-friendly Python web application built using **Flask**, **SQLite**, **HTML5**, **CSS3**, and **JavaScript** for tracking personal daily expenses locally on localhost.

Developed as an internship submission for **Intern Crowd Python Development Internship (Week 3 & Week 4 Project)**.

Repository Link: [https://github.com/Mali-Swathi/expense-tracker](https://github.com/Mali-Swathi/expense-tracker)

---

## 🌟 Project Overview

The **Expense Tracker** application allows users to record, categorize, manage, analyze, and track their expenses effortlessly. It provides an intuitive graphical user interface (GUI) with real-time summary statistics, category-wise spending aggregation, interactive filtering, and dynamic chart visualizations.

---

## ✨ Key Features

1. **Dashboard Overview**: Displays total expenses count, overall amount spent, current month's total, active category count, recent transactions, and category spending highlights.
2. **Add Expense**: Record new expenses with description, category, positive amount, date picker, and optional notes.
3. **View & Search Expenses**: Interactive table displaying all transactions sorted by newest first, with live text search, category filtering, and amount sorting options.
4. **Update / Edit Expense**: Pre-filled update forms allowing modification of existing transactions with instant flash feedback.
5. **Delete Expense**: Safe removal of transactions with client-side confirmation dialogs to prevent accidental deletion.
6. **Automatic Calculations**: Dynamic SQL aggregations calculating overall totals, monthly totals, and category-wise spending totals.
7. **Category Breakdown & Visual Charts**: Dedicated Category Summary page presenting item counts, totals, percentage shares, and an interactive **Chart.js** doughnut chart.
8. **Automated SQLite Data Persistence**: Zero configuration database creation on first app startup.
9. **Responsive & Modern UI**: Built with custom modern CSS, color-coded category badges, card layouts, and mobile-responsive navigation.

---

## 🛠️ Technology Stack

- **Backend**: Python 3, Flask Web Framework
- **Database**: SQLite3 (Built-in Python module)
- **Frontend**: HTML5, Modern CSS3 (CSS Variables, Flexbox/Grid), JavaScript (ES6)
- **Visuals**: Chart.js (CDN with graceful offline fallback)
- **Architecture**: Model-View-Template (MVT / MVC pattern)

---

## 📁 Project Structure

```text
expense-tracker/
│
├── app.py                      # Flask server, routes, database connections & validation logic
├── requirements.txt            # Python dependencies (Flask)
├── README.md                   # Project documentation and setup guide
├── expenses.db                 # SQLite database (Auto-created on first run)
│
├── templates/                  # HTML Templates
│   ├── base.html               # Main layout wrapper with navigation & flash alerts
│   ├── index.html              # Dashboard home page
│   ├── add_expense.html        # Form to add a new expense
│   ├── expenses.html           # Table view with search, filters & action buttons
│   ├── edit_expense.html       # Form to edit an existing expense
│   └── category_summary.html   # Category-wise metrics and Chart.js chart
│
├── static/                     # Static Web Assets
│   ├── css/
│   │   └── style.css           # Custom modern design system
│   └── js/
│       └── script.js           # Client interactions, flash timers & Chart.js logic
│
└── screenshots/                # Submission Screenshots Folder
    └── README.txt              # Guide for captured screenshots
```

---

## 🚀 Installation & Setup Guide (Windows)

Follow these simple step-by-step instructions to run the application on your computer:

### Step 1: Open Terminal / PowerShell in Project Directory
Navigate to the project root directory where `app.py` is located.

### Step 2: Create a Python Virtual Environment
Run the following command in PowerShell / Command Prompt:
```powershell
python -m venv venv
```

### Step 3: Activate the Virtual Environment
On Windows Command Prompt / PowerShell:
```powershell
venv\Scripts\activate
```
*(You will see `(venv)` prefix in your terminal prompt once activated).*

### Step 4: Install Dependencies
Install Flask using the provided `requirements.txt`:
```powershell
pip install -r requirements.txt
```

### Step 5: Start the Flask Application
Run the Python application:
```powershell
python app.py
```

### Step 6: Access Localhost Web Application
Open your web browser (Chrome, Edge, Firefox) and navigate to:
```text
http://127.0.0.1:5000/
```

### Step 7: Upload Project to GitHub
To push this project to your GitHub repository ([Mali-Swathi/expense-tracker](https://github.com/Mali-Swathi/expense-tracker)), run:
```powershell
git init
git add .
git commit -m "Initial commit: Expense Tracker Intern Crowd Week 3 & 4 Submission"
git branch -M main
git remote add origin https://github.com/Mali-Swathi/expense-tracker.git
git push -u origin main
```

---

## 🗄️ Database Schema & Storage

The application uses **SQLite** (`expenses.db`), which requires no manual setup. The database and table are generated automatically upon starting `app.py`.

### Table Schema: `expenses`
| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique identifier for each expense |
| `description` | `TEXT` | `NOT NULL` | Name or description of the expense |
| `category` | `TEXT` | `NOT NULL` | Expense category (Food, Travel, etc.) |
| `amount` | `REAL` | `NOT NULL` | Expense amount in Rupees (positive value) |
| `date` | `TEXT` | `NOT NULL` | Transaction date (`YYYY-MM-DD`) |
| `notes` | `TEXT` | `NULL` | Optional supplementary notes |

---

## 🔗 Flask Application Routes

| Route | HTTP Method | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Home Dashboard showing stats, recent expenses & summary cards |
| `/add` | `GET`, `POST` | Form for adding a new expense record with input validation |
| `/expenses` | `GET` | View all expenses with search, category filtering & sorting |
| `/edit/<id>` | `GET`, `POST` | Pre-filled form to update an existing expense record |
| `/delete/<id>` | `POST` | Safely delete an expense by ID |
| `/categories` | `GET` | Category-wise summary table & Chart.js visualization |

---

## 📸 Screenshots Guidance

Screenshots are required for the **Intern Crowd** submission. Please refer to `screenshots/README.txt` for details. Recommended captures:
1. `01_dashboard.png` - Home Dashboard view
2. `02_add_expense_form.png` - Add Expense form
3. `03_all_expenses_table.png` - All Expenses list & filters
4. `04_edit_expense.png` - Pre-filled Edit form
5. `05_category_summary_chart.png` - Category Summary table & Chart

---

## 🎓 Internship Requirements Checklist (Intern Crowd Week 3 & 4)

- [x] Add an expense
- [x] Enter expense category
- [x] Enter amount (validated positive number)
- [x] View all expenses
- [x] Calculate total expenses automatically
- [x] View expenses category-wise
- [x] Delete an expense (with confirmation alert)
- [x] Update/edit an expense
- [x] Provide clean Python source code
- [x] Easy to run on localhost
- [x] Screenshot-friendly modern UI
- [x] Prepared for GitHub repository upload

---

## 🚀 Future Enhancements

- Export expense logs to CSV or PDF reports.
- Set monthly budget limits per category with warning notifications.
- Support multi-currency selection.
- User authentication and multi-user profile support.

---

## 📜 License

This project is open-source and created for educational & internship submission purposes.
