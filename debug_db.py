import sqlite3

def dump_db():
    conn = sqlite3.connect('instance/laundry.db')
    conn.row_factory = sqlite3.Row
    print("=== ORDERS ===")
    for row in conn.execute('SELECT * FROM orders').fetchall():
        print(dict(row))
    
    print("\n=== ADDRESSES ===")
    for row in conn.execute('SELECT * FROM addresses').fetchall():
        print(dict(row))
        
    print("\n=== MULTI TABLE ORDER INFO ===")
    query = """
    SELECT 
        orders.id as order_id, 
        users.name as customer_name,
        users.email as customer_email,
        users.phone as customer_phone,
        addresses.address_line as pickup_address,
        addresses.city as pickup_city
    FROM orders
    JOIN users ON orders.customer_id = users.id
    JOIN addresses ON orders.pickup_address_id = addresses.id
    """
    for row in conn.execute(query).fetchall():
        print(dict(row))
        
if __name__ == '__main__':
    dump_db()
