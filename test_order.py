import sys
import traceback
sys.path.append('.')
from app import app, db
from models import User, Provider, Address, Order, OrderItem, Service
from datetime import datetime

try:
    with app.app_context():
        customer = User.query.filter_by(user_type='customer').first()
        provider = Provider.query.first()
        address = Address.query.filter_by(user_id=customer.id).first()
        service = Service.query.filter_by(provider_id=provider.id).first()
        
        if not (customer and provider and address and service):
            print("Missing seed data to test order.")
            sys.exit(1)
            
        print(f"Creating order for {customer.name} with provider {provider.business_name}")
        
        new_order = Order(
            customer_id=customer.id,
            provider_id=provider.id,
            pickup_address_id=address.id,
            delivery_address_id=address.id,
            pickup_date=datetime.now().date(),
            pickup_time_slot="09:00-11:00",
            status='Order Placed',
            total_amount=10.0,
            payment_method='COD',
            payment_status='Pending'
        )
        db.session.add(new_order)
        db.session.commit()
        print("Order created successfully! ID:", new_order.id)
except Exception:
    traceback.print_exc()
