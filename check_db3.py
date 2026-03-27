import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()
cursor.execute("SELECT id, name, email, user_type, phone FROM users ORDER BY id DESC LIMIT 5")
rows = cursor.fetchall()

with open('db_output.txt', 'w') as f:
    f.write("ID | Name | Email | User Type | Phone\n")
    f.write("-" * 50 + "\n")
    for row in rows:
        f.write(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}\n")
conn.close()
