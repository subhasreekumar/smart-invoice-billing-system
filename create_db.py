import sqlite3

# Connect to database (it will create database.db if it doesn't exist)
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Create table "invoices"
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

print("Table created successfully!")

# Commit changes and close connection
conn.commit()
conn.close()
