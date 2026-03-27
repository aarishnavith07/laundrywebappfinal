import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()

cursor.execute("SELECT id, name, email, user_type FROM users")
for u in cursor.fetchall():
    print(u)

print("\n--- Providers ---")
cursor.execute("SELECT id, user_id, business_name FROM providers")
for p in cursor.fetchall():
    print(p)

conn.close()
