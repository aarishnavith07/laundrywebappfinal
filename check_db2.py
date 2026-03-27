import sqlite3

conn = sqlite3.connect('instance/laundry.db')
cursor = conn.cursor()
cursor.execute("SELECT id, name, email, user_type, phone FROM users ORDER BY id DESC LIMIT 5")
rows = cursor.fetchall()
print("ID | Name | Email | User Type | Phone")
print("-" * 50)
for row in rows:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
conn.close()
