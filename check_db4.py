import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()
cursor.execute("SELECT id, name, email FROM users ORDER BY id DESC")
rows = cursor.fetchall()
with open('db_output2.txt', 'w') as f:
    for row in rows:
        f.write(f"{row[0]} | {row[1]} | {row[2]}\n")
conn.close()
