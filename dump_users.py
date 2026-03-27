import sqlite3
conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()
cursor.execute('SELECT id, name, email FROM users ORDER BY id DESC')
rows = cursor.fetchall()
for row in rows:
    print(f"{row[0]} | {row[1]} | {row[2]}")
conn.close()
