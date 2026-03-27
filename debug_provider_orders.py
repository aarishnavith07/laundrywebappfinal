import sqlite3

conn = sqlite3.connect('instance/laundry.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("--- Providers and their Users ---")
cursor.execute("""
    SELECT p.id as provider_id, p.user_id, u.email, p.business_name 
    FROM providers p 
    JOIN users u ON p.user_id = u.id
""")
providers = cursor.fetchall()
for p in providers:
    print(f"Provider ID: {p['provider_id']}, User ID: {p['user_id']}, Email: {p['email']}, Business: {p['business_name']}")

print("\n--- Orders for each Provider ---")
for p in providers:
    cursor.execute("SELECT COUNT(*) FROM orders WHERE provider_id = ?", (p['provider_id'],))
    count = cursor.fetchone()[0]
    print(f"Provider {p['provider_id']} has {count} orders.")

conn.close()
