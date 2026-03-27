from app import app, db
from models import User, Provider, Service, Address, Order, OrderItem, OrderTracking
from datetime import datetime, timedelta
import random

def seed_data():
    with app.app_context():
        # ... (Previous code remains, but I will overwrite for simplicity to ensure dependencies) ...
        # Actually I should probably check if providers exist to avoid duplicates if I run it again
        # But for now, let's just make sure we have the providers and services first.
        
        # 1. Create/Get Providers
        providers_data = [
            {
                "name": "Sparkle Clean Laundry",
                "email": "sparkle@example.com",
                "area": "Downtown",
                "services": [
                    {"name": "Wash & Fold", "price": 2.50, "desc": "Standard wash and fold service"},
                    {"name": "Dry Cleaning", "price": 5.00, "desc": "Professional dry cleaning"}
                ]
            },
            {
                "name": "QuickWash Hub",
                "email": "quickwash@example.com",
                "area": "Uptown",
                "services": [
                    {"name": "Express Wash", "price": 3.50, "desc": "Ready in 4 hours"},
                    {"name": "Ironing", "price": 1.50, "desc": "Steam ironing per item"}
                ]
            }
        ]

        # Use a list to store provider objects for order creation
        provider_objs = []

        for p_data in providers_data:
            user = User.query.filter_by(email=p_data['email']).first()
            if not user:
                user = User(name=p_data['name'], email=p_data['email'], user_type='provider', phone='555-0100')
                user.set_password('password123')
                db.session.add(user)
                db.session.commit()
            
            provider = Provider.query.filter_by(user_id=user.id).first()
            if not provider:
                provider = Provider(user_id=user.id, business_name=p_data['name'], service_area=p_data['area'], rating=4.8)
                db.session.add(provider)
                db.session.commit()
            
            provider_objs.append(provider)

            for s_data in p_data['services']:
                existing_service = Service.query.filter_by(provider_id=provider.id, service_name=s_data['name']).first()
                if not existing_service:
                    service = Service(provider_id=provider.id, service_name=s_data['name'], price_per_kg=s_data['price'], description=s_data['desc'])
                    db.session.add(service)
        
        db.session.commit()

        # 2. Create Dummy Customers and Addresses
        customers = []
        for i in range(1, 4):
            email = f'customer{i}@example.com'
            user = User.query.filter_by(email=email).first()
            if not user:
                user = User(name=f'Customer {i}', email=email, user_type='customer', phone=f'555-000{i}')
                user.set_password('password123')
                db.session.add(user)
                db.session.commit()
            
            customers.append(user)
            
            if not Address.query.filter_by(user_id=user.id).first():
                addr = Address(user_id=user.id, address_line=f'{i}0{i} Main St', city='Metropolis', state='NY', zip_code='10001', is_default=True)
                db.session.add(addr)
                db.session.commit()
        
        # 3. Create Dummy Orders
        if Order.query.count() < 5:  # Only seed if low on orders
            statuses = ['Order Placed', 'Pickup Scheduled', 'In Process', 'Ready for Delivery', 'Delivered']
            
            for _ in range(10):  # Create 10 random orders
                customer = random.choice(customers)
                provider = random.choice(provider_objs)
                status = random.choice(statuses)
                
                # Get services for this provider
                services = Service.query.filter_by(provider_id=provider.id).all()
                if not services: continue
                
                pickup_addr = Address.query.filter_by(user_id=customer.id).first()
                
                # Calculate dates
                created_at = datetime.now() - timedelta(days=random.randint(0, 7))
                pickup_date = created_at + timedelta(days=1)
                
                order = Order(
                    customer_id=customer.id,
                    provider_id=provider.id,
                    pickup_address_id=pickup_addr.id if pickup_addr else None,
                    delivery_address_id=pickup_addr.id if pickup_addr else None,
                    pickup_date=pickup_date.date(),
                    pickup_time_slot="09:00-11:00",
                    status=status,
                    total_amount=0, # Will calc below
                    created_at=created_at
                )
                db.session.add(order)
                db.session.flush()
                
                # Add items
                total = 0
                num_items = random.randint(1, 3)
                for _ in range(num_items):
                    srv = random.choice(services)
                    qty = random.randint(2, 10)
                    price = srv.price_per_kg
                    total += price * qty
                    
                    item = OrderItem(order_id=order.id, service_id=srv.id, garment_type=srv.service_name, quantity=qty, price=price)
                    db.session.add(item)
                
                order.total_amount = total
                
                # Add tracking
                track = OrderTracking(order_id=order.id, status="Order Placed", timestamp=created_at)
                db.session.add(track)
                
                if status != "Order Placed":
                    track2 = OrderTracking(order_id=order.id, status=status, timestamp=datetime.now())
                    db.session.add(track2)

            db.session.commit()
            print("Seeded 10 dummy orders.")
        else:
            print("Orders already exist, skipping seed.")

if __name__ == '__main__':
    seed_data()
