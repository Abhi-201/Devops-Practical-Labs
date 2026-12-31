from flask import Flask, render_template, request
import psycopg2
import os

app = Flask(__name__, template_folder='../templates',static_folder='../static')

"""
def get_db_connection():
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="dailyspend",
        user="dailyspend",  
        password="spend123",
        port="5433"
    )
    return conn
"""

def get_db_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        database=os.getenv("DB_NAME", "dailyspend"),
        user=os.getenv("DB_USER", "dailyspend"),
        password=os.getenv("DB_PASSWORD", "spend123"),
        port=os.getenv("DB_PORT", "5433")
    )
    return conn


def create_expenses_table():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id SERIAL PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            amount DECIMAL(10, 2) NOT NULL,
            category VARCHAR(100),
            date DATE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id SERIAL PRIMARY KEY,
            source VARCHAR(100) NOT NULL,
            amount DECIMAL(10, 2) NOT NULL,
            date DATE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS income (
            id SERIAL PRIMARY KEY,
            source VARCHAR(100) NOT NULL,
            amount DECIMAL(10, 2) NOT NULL,
            date DATE
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

def get_expenses():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    expenses = cursor.fetchall()

    cursor.close()
    conn.close()

    return expenses

def get_income():
    conn= get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM income ORDER BY date DESC")
    income = cursor.fetchall()

    cursor.close()
    conn.close()

    return income

def get_all_transactions():
    expenses = get_expenses()
    income = get_income()

    transactions = []

    for expense in expenses:
        transactions.append({
            "type": "expense",
            "description": expense[1],
            "amount": expense[2],
            "category": expense[3],
            "date": expense[4]
        })

    for item in income:
        transactions.append({
            "type": "income",
            "description": item[1],
            "amount": item[2],
            "category": "",
            "date": item[3]
        })

    transactions.sort(key=lambda item: item["date"], reverse=True)

    return transactions

def get_total_expenses():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses")
    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total  

def get_total_income():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM income")
    total = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return total    

def get_total_balance():
    total_income = get_total_income()
    total_expenses = get_total_expenses()
    return total_income - total_expenses


@app.route("/add-expense", methods=["POST"])
def add_expense():
    conn = get_db_connection()
    cursor = conn.cursor()

    title = request.form["title"]
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]

    cursor.execute("""
        INSERT INTO expenses (title, amount, category, date)
        VALUES (%s, %s, %s, %s)
    """, (title, amount, category, date))

    conn.commit()
    cursor.close()
    conn.close()

    return "Expense added successfully!"

@app.route("/add-income", methods=["POST"])
def add_income():
    conn = get_db_connection()
    cursor = conn.cursor()

    source = request.form["source"]
    amount = request.form["amount"]
    date = request.form["date"]

    cursor.execute("""
        INSERT INTO income (source, amount, date)
        VALUES (%s, %s, %s)
    """, (source, amount, date))

    conn.commit()
    cursor.close()
    conn.close()
    return "Income added successfully!"


    
@app.route("/")
def home():
    expenses = get_expenses()
    total_expenses = get_total_expenses()
    total_income = get_total_income()
    total_balance = get_total_balance()
    income = get_income()
    transactions = get_all_transactions()
    return render_template("index.html", expenses=expenses, total_expenses=total_expenses, total_income=total_income, total_balance=total_balance, income=income, 
                           transactions=transactions)

if __name__ == "__main__":
    create_expenses_table()
    app.run(host="0.0.0.0", port=5000)