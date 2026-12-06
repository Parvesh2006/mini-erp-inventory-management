
import sqlite3

connection = sqlite3.connect("inventory.db")
cursor = connection.cursor()

products = [
    ("Cotton T-Shirt", "Clothing", 50, 499),
    ("Jeans", "Clothing", 20, 999),
    ("Formal Shirt", "Clothing", 8, 799),
    ("Sneakers", "Footwear", 15, 1499)
]
cursor.execute("SELECT COUNT(*) FROM products")
count = cursor.fetchone()[0]

if count == 0:

    cursor.executemany("""
    INSERT INTO products (item_name, category, quantity, price)
    VALUES (?, ?, ?, ?)
    """, products)

    connection.commit()
    print("Products inserted successfully!")

else:
    print("Products already exist. Skipping insertion.")
cursor.execute("SELECT * FROM products")

for product in cursor.fetchall():
    print(product)

connection.close()
