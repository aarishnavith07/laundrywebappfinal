import sqlite3
import os
from werkzeug.security import generate_password_hash

db_path = os.path.join('instance', 'laundry.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check if admin already exists
cursor.execute("SELECT id FROM users WHERE email='admin@laundry.com'")
if cursor.fetchone():
    print("Admin already exists.")
else:
    password_hash = generate_password_hash('admin123')
    cursor.execute("""
        INSERT INTO users (name, email, password_hash, user_type, phone, created_at)
        VALUES (?, ?, ?, ?, ?, datetime('now'))
    """, ('Admin User', 'admin@laundry.com', password_hash, 'admin', '0000000000'))
    conn.commit()
    print("Admin user created (admin@laundry.com / admin123)")

conn.close()
