import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()

print("--- Providers ---")
cursor.execute("SELECT id, user_id, business_name FROM providers")
for p in cursor.fetchall():
    print(p)

print("\n--- Orders ---")
cursor.execute("SELECT id, customer_id, provider_id, status, total_amount FROM orders")
orders = cursor.fetchall()
print(f"Total orders: {len(orders)}")
for o in orders:
    print(o)

conn.close()
