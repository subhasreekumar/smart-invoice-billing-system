from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)
DATABASE = 'database.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS invoices(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            item TEXT,
            quantity INTEGER,
            price REAL,
            total REAL,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_invoice():
    if request.method == 'POST':
        customer_name = request.form['customer_name']
        item = request.form['item']
        quantity = int(request.form['quantity'])
        price = float(request.form['price'])
        total = quantity * price
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO invoices (customer_name, item, quantity, price, total, date) VALUES (?, ?, ?, ?, ?, ?)",
                       (customer_name, item, quantity, price, total, date))
        conn.commit()
        conn.close()
        return redirect(url_for('view_invoices'))

    return render_template('add_invoice.html')

@app.route('/invoices')
def view_invoices():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM invoices")
    invoices = cursor.fetchall()
    conn.close()
    return render_template('view_invoices.html', invoices=invoices)

@app.route('/delete/<int:id>')
def delete_invoice(id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM invoices WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('view_invoices'))

if __name__ == '__main__':
    app.run(debug=True)
