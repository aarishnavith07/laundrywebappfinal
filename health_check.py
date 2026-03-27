import sys
sys.path.append('.')
from app import app, db
from models import User, Provider, Service, Address, Order, OrderItem

def health_check():
    with app.app_context():
        print("Checking Database Integrity...")
        
        # 1. Orders without valid provider
        bad_orders = Order.query.filter(~Order.provider_id.in_(db.session.query(Provider.id))).all()
        if bad_orders:
            print(f"CRITICAL: Found {len(bad_orders)} orders with invalid provider_id!")
        else:
            print("All orders have valid providers.")
            
        # 2. Services without valid provider
        bad_services = Service.query.filter(~Service.provider_id.in_(db.session.query(Provider.id))).all()
        if bad_services:
            print(f"CRITICAL: Found {len(bad_services)} services with invalid provider_id!")
        else:
            print("All services have valid providers.")
            
        # 3. Providers without valid user
        bad_providers = Provider.query.filter(~Provider.user_id.in_(db.session.query(User.id))).all()
        if bad_providers:
            print(f"CRITICAL: Found {len(bad_providers)} providers with invalid user_id!")
        else:
            print("All providers have valid users.")
            
        # 4. Check for orphaned addresses
        bad_addresses = Address.query.filter(~Address.user_id.in_(db.session.query(User.id))).all()
        if bad_addresses:
            print(f"WARNING: Found {len(bad_addresses)} addresses with invalid user_id.")
        else:
            print("All addresses have valid users.")

        print("Integrity check complete.")

if __name__ == '__main__':
    health_check()
