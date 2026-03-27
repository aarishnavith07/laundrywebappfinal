import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()

cursor.execute("SELECT id, delivery_date FROM orders WHERE provider_id = 3")
for o in cursor.fetchall():
    print(o)

conn.close()
