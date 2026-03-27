import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()

cursor.execute("SELECT id, name FROM users WHERE id IN (1, 10)")
for u in cursor.fetchall():
    print(u)

conn.close()
