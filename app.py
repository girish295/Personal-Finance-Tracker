from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
from datetime import datetime, date
import calendar

app = Flask(__name__)
app.secret_key = 'finance_tracker_secret'

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'NewPassword123',
    'database': 'finance_db'
}

INCOME_CATEGORIES    = ['Salary', 'Freelance', 'Business', 'Investment', 'Gift', 'Other Income']
EXPENSE_CATEGORIES   = ['Food', 'Transport', 'Shopping', 'Entertainment', 'Health', 'Education', 'Rent', 'Utilities', 'Other Expense']

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# ── HOME / DASHBOARD ──
@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # totals
    cursor.execute("SELECT COALESCE(SUM(amount),0) as total FROM transactions WHERE type='income'")
    total_income = float(cursor.fetchone()['total'])

    cursor.execute("SELECT COALESCE(SUM(amount),0) as total FROM transactions WHERE type='expense'")
    total_expense = float(cursor.fetchone()['total'])

    balance = total_income - total_expense

    # this month
    now = datetime.now()
    cursor.execute("""
        SELECT COALESCE(SUM(amount),0) as total FROM transactions
        WHERE type='income' AND MONTH(date)=%s AND YEAR(date)=%s
    """, (now.month, now.year))
    month_income = float(cursor.fetchone()['total'])

    cursor.execute("""
        SELECT COALESCE(SUM(amount),0) as total FROM transactions
        WHERE type='expense' AND MONTH(date)=%s AND YEAR(date)=%s
    """, (now.month, now.year))
    month_expense = float(cursor.fetchone()['total'])

    # recent 5 transactions
    cursor.execute("""
        SELECT * FROM transactions ORDER BY date DESC, id DESC LIMIT 5
    """)
    recent = cursor.fetchall()

    # expense by category (for pie chart)
    cursor.execute("""
        SELECT category, SUM(amount) as total FROM transactions
        WHERE type='expense' GROUP BY category ORDER BY total DESC
    """)
    expense_by_cat = cursor.fetchall()

    # last 6 months trend (for bar chart)
    cursor.execute("""
        SELECT MONTH(date) as month, YEAR(date) as year,
               SUM(CASE WHEN type='income' THEN amount ELSE 0 END) as income,
               SUM(CASE WHEN type='expense' THEN amount ELSE 0 END) as expense
        FROM transactions
        GROUP BY YEAR(date), MONTH(date)
        ORDER BY YEAR(date) DESC, MONTH(date) DESC
        LIMIT 6
    """)
    monthly_trend = cursor.fetchall()
    monthly_trend = list(reversed(monthly_trend))

    cursor.close()
    conn.close()

    return render_template('index.html',
        total_income=total_income, total_expense=total_expense, balance=balance,
        month_income=month_income, month_expense=month_expense,
        recent=recent, expense_by_cat=expense_by_cat, monthly_trend=monthly_trend,
        current_month=calendar.month_name[now.month])

# ── ADD TRANSACTION ──
@app.route('/add', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        txn_type    = request.form['type']
        category    = request.form['category']
        amount      = float(request.form['amount'])
        description = request.form['description']
        txn_date    = request.form['date']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO transactions (type, category, amount, description, date) VALUES (%s,%s,%s,%s,%s)",
            (txn_type, category, amount, description, txn_date)
        )
        conn.commit()
        cursor.close()
        conn.close()
        flash(f'{txn_type.title()} of ₹{amount} added successfully!', 'success')
        return redirect(url_for('index'))

    today = date.today().strftime('%Y-%m-%d')
    return render_template('add_transaction.html',
        income_cats=INCOME_CATEGORIES, expense_cats=EXPENSE_CATEGORIES, today=today)

# ── TRANSACTION HISTORY ──
@app.route('/history')
def history():
    filter_type  = request.args.get('type', 'all')
    filter_month = request.args.get('month', '')
    filter_cat   = request.args.get('category', '')

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query  = "SELECT * FROM transactions WHERE 1=1"
    params = []

    if filter_type != 'all':
        query += " AND type=%s"
        params.append(filter_type)
    if filter_month:
        query += " AND DATE_FORMAT(date, '%Y-%m')=%s"
        params.append(filter_month)
    if filter_cat:
        query += " AND category=%s"
        params.append(filter_cat)

    query += " ORDER BY date DESC, id DESC"
    cursor.execute(query, params)
    transactions = cursor.fetchall()

    cursor.execute("SELECT DISTINCT category FROM transactions ORDER BY category")
    all_cats = [r['category'] for r in cursor.fetchall()]

    cursor.close()
    conn.close()

    total = sum(t['amount'] if t['type']=='income' else -t['amount'] for t in transactions)
    return render_template('history.html',
        transactions=transactions, filter_type=filter_type,
        filter_month=filter_month, filter_cat=filter_cat,
        all_cats=all_cats, total=total)

# ── DELETE ──
@app.route('/delete/<int:txn_id>', methods=['POST'])
def delete_transaction(txn_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transactions WHERE id=%s", (txn_id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('Transaction deleted.', 'success')
    return redirect(url_for('history'))

# ── EDIT ──
@app.route('/edit/<int:txn_id>', methods=['GET', 'POST'])
def edit_transaction(txn_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        txn_type    = request.form['type']
        category    = request.form['category']
        amount      = float(request.form['amount'])
        description = request.form['description']
        txn_date    = request.form['date']
        cursor.execute("""
            UPDATE transactions SET type=%s, category=%s, amount=%s, description=%s, date=%s
            WHERE id=%s
        """, (txn_type, category, amount, description, txn_date, txn_id))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Transaction updated!', 'success')
        return redirect(url_for('history'))

    cursor.execute("SELECT * FROM transactions WHERE id=%s", (txn_id,))
    txn = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('edit_transaction.html', txn=txn,
        income_cats=INCOME_CATEGORIES, expense_cats=EXPENSE_CATEGORIES)

if __name__ == '__main__':
    app.run(debug=True)
