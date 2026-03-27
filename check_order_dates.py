import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()

cursor.execute("SELECT id, created_at FROM orders WHERE provider_id = 3 ORDER BY created_at DESC")
for o in cursor.fetchall():
    print(o)

conn.close()
