from app import app
from models import db, Order, User, Provider

with app.app_context():
    # Provider 3
    provider_id = 3
    orders = Order.query.filter_by(provider_id=provider_id).all()
    print(f"Provider {provider_id} has {len(orders)} orders.")
    for o in orders:
        customer_exists = User.query.get(o.customer_id) is not None
        print(f"Order #{o.id}: Customer ID={o.customer_id}, Customer Exists={customer_exists}")
        if not customer_exists:
            print(f"!!! CRITICAL: Order #{o.id} has no valid customer in DB!")
