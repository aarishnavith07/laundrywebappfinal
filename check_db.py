import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()
cursor.execute("SELECT id, name, email, user_type, phone FROM users ORDER BY id DESC LIMIT 5")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()
