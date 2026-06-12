import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'feiyi.db')

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("UPDATE products SET image = '🧺' WHERE id = 1")
cursor.execute("UPDATE products SET image = '🧺' WHERE id = 2")
cursor.execute("UPDATE products SET image = '🎀' WHERE id = 3")
cursor.execute("UPDATE products SET image = '👟' WHERE id = 4")
cursor.execute("UPDATE products SET image = '🎨' WHERE id = 5")
cursor.execute("UPDATE products SET image = '✂️' WHERE id = 6")
conn.commit()

cursor.execute("SELECT id, name, image FROM products")
products = cursor.fetchall()
print("Reset products to emoji:")
for p in products:
    print(f"ID: {p[0]}, Name: {p[1]}, Image: {p[2]}")

conn.close()
print("Database reset successfully!")
