from app import app
from models import db, Order

with app.app_context():
    # Fix the crazy revenue order
    order21 = Order.query.get(21)
    if order21 and order21.total_amount > 1000000:
        print(f"Fixing Order #21: {order21.total_amount} -> 48.0")
        order21.total_amount = 48.0
        db.session.commit()
    
    # Fix Order #36 if needed (20313.0 is also high)
    order36 = Order.query.get(36)
    if order36 and order36.total_amount > 10000:
        print(f"Fixing Order #36: {order36.total_amount} -> 55.0")
        order36.total_amount = 55.0
        db.session.commit()

    print("DB Data cleanup finished.")
