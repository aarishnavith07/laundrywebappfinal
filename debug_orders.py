from app import app
from models import db, Order, User, Provider

with app.app_context():
    provider_user = User.query.filter_by(user_type='provider').first()
    if not provider_user:
        print("No provider found")
    else:
        print(f"Provider User: {provider_user.email}, ID: {provider_user.id}")
        provider = Provider.query.filter_by(user_id=provider_user.id).first()
        if not provider:
             print("No provider profile found")
        else:
            print(f"Provider Profile ID: {provider.id}")
            orders = Order.query.filter_by(provider_id=provider.id).all()
            print(f"Total orders for this provider: {len(orders)}")
            for o in orders:
                print(f"Order #{o.id}: Status={o.status}, Amount={o.total_amount}, Customer ID={o.customer_id}")
