import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from tkinter import Tk, Label, Entry, Button, StringVar, messagebox


# Database setup
def setup_database():
    conn = sqlite3.connect('finance_manager.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS transactions
                 (id INTEGER PRIMARY KEY, date TEXT, category TEXT, amount REAL, type TEXT)''')
    conn.commit()
    conn.close()


# Add transaction
def add_transaction(date, category, amount, type):
    conn = sqlite3.connect('finance_manager.db')
    c = conn.cursor()
    c.execute("INSERT INTO transactions (date, category, amount, type) VALUES (?, ?, ?, ?)",
              (date, category, amount, type))
    conn.commit()
    conn.close()


# Generate report
def generate_report():
    conn = sqlite3.connect('finance_manager.db')
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()

    total_income = df[df['type'] == 'income']['amount'].sum()
    total_expenses = df[df['type'] == 'expense']['amount'].sum()
    savings = total_income - total_expenses

    print(f"Total Income: ${total_income}")
    print(f"Total Expenses: ${total_expenses}")
    print(f"Savings: ${savings}")

    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)
    df.groupby('category')['amount'].sum().plot(kind='pie', autopct='%1.1f%%')
    plt.title('Expense Breakdown')
    plt.show()


# GUI setup
def setup_gui():
    root = Tk()
    root.title("Personal Finance Manager")

    Label(root, text="Date (YYYY-MM-DD)").grid(row=0)
    Label(root, text="Category").grid(row=1)
    Label(root, text="Amount").grid(row=2)
    Label(root, text="Type (income/expense)").grid(row=3)

    date_var = StringVar()
    category_var = StringVar()
    amount_var = StringVar()
    type_var = StringVar()

    Entry(root, textvariable=date_var).grid(row=0, column=1)
    Entry(root, textvariable=category_var).grid(row=1, column=1)
    Entry(root, textvariable=amount_var).grid(row=2, column=1)
    Entry(root, textvariable=type_var).grid(row=3, column=1)

    Button(root, text='Add Transaction',
           command=lambda: add_transaction(date_var.get(), category_var.get(), float(amount_var.get()),
                                           type_var.get())).grid(row=4, column=0)
    Button(root, text='Generate Report', command=generate_report).grid(row=4, column=1)

    root.mainloop()


if __name__ == "__main__":
    setup_database()
    setup_gui()