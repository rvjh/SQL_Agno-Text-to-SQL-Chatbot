import sqlite3

conn = sqlite3.connect("store.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_name TEXT,
    price INTEGER
)
""")

customers = [
    (1, "Alice", "alice@email.com", "New York"),
    (2, "Bob", "bob@email.com", "London"),
    (3, "Charlie", "charlie@email.com", "Paris")
]

products = [
    (1, 1, "iPhone", 1200),
    (2, 1, "MacBook", 2400),
    (3, 2, "Samsung TV", 900),
    (4, 3, "iPad", 800)
]

cursor.executemany("INSERT INTO customers VALUES (?,?,?,?)", customers)
cursor.executemany("INSERT INTO products VALUES (?,?,?,?)", products)

conn.commit()
conn.close()

print("Database created successfully!")