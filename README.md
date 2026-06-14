# Personal Finance Tracker

A full-stack web application to track personal income and expenses with visual charts.
Built with Python (Flask) + MySQL + HTML/CSS/JS + Chart.js.

## Features
- Add income and expense transactions with category, amount, date, and description
- Edit and delete any transaction
- Dashboard with total balance, total income, total expense, and monthly savings
- Pie chart showing expense breakdown by category
- Bar chart showing last 6 months income vs expense trend
- Transaction history with filters (type, category, month)
- Color-coded income (green) and expense (red) display

## Tech Stack
- **Backend:** Python, Flask
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript
- **Charts:** Chart.js
- **Libraries:** mysql-connector-python

## Setup Instructions

### 1. Set up the database
```bash
mysql -u root -p < setup_db.sql
```
Or inside MySQL:
```sql
source setup_db.sql
```

### 2. Update DB credentials in app.py
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_PASSWORD',   # ← change this
    'database': 'finance_db'
}
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in browser
```
http://localhost:5000
```

## Project Structure
```
finance-tracker/
├── app.py                      # Flask backend (routes + DB logic)
├── setup_db.sql                # MySQL schema + sample data
├── requirements.txt
├── templates/
│   ├── base.html                # Shared navbar + layout
│   ├── index.html               # Dashboard with charts
│   ├── add_transaction.html     # Add income/expense form
│   ├── edit_transaction.html    # Edit transaction form
│   └── history.html             # All transactions with filters
└── static/
    ├── css/style.css            # All styles
    └── js/main.js               # Charts + alerts
```

## Database Schema
**Table: transactions**
| Column      | Type                       | Description              |
|-------------|----------------------------|---------------------------|
| id          | INT (PK, auto increment)   | Unique ID                  |
| type        | ENUM('income','expense')   | Transaction type           |
| category    | VARCHAR(50)                | Category (Food, Salary...) |
| amount      | DECIMAL(10,2)              | Amount in ₹                |
| description | VARCHAR(200)               | Optional note              |
| date        | DATE                       | Transaction date           |
| created_at  | TIMESTAMP                  | Record creation time       |
