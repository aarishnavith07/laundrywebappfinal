import sqlite3

try:
    conn = sqlite3.connect('dist/LaundryLink/_internal/instance/laundry.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()
    print("dist database users:")
    for row in rows:
        print(row)
    conn.close()
except Exception as e:
    print(e)
