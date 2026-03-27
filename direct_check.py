import sqlite3
import os

db_path = os.path.join('instance', 'laundry.db')
if not os.path.exists(db_path):
    print(f"DB not found at {db_path}")
    sys.exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()
print("Direct SQLite connection successful.")

cursor.execute("SELECT user_type, COUNT(*) FROM users GROUP BY user_type")
rows = cursor.fetchall()
print("User types and counts:")
for row in rows:
    print(f"- {row[0]}: {row[1]}")

conn.close()
