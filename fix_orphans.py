import sys
sys.path.append('.')
from app import app, db
from models import User, Provider, DeliveryPersonnel

def fix_orphans():
    with app.app_context():
        # Find providers without profile
        orphaned_providers = User.query.filter_by(user_type='provider').filter(~User.id.in_(db.session.query(Provider.user_id))).all()
        print(f"Fixing {len(orphaned_providers)} orphaned providers...")
        for user in orphaned_providers:
            p = Provider(user_id=user.id, business_name=f"{user.name}'s Laundry", service_area="Default Area")
            db.session.add(p)
            
        # Find delivery without profile
        orphaned_delivery = User.query.filter_by(user_type='delivery').filter(~User.id.in_(db.session.query(DeliveryPersonnel.user_id))).all()
        print(f"Fixing {len(orphaned_delivery)} orphaned delivery partners...")
        for user in orphaned_delivery:
            dp = DeliveryPersonnel(user_id=user.id, vehicle_type='Bike')
            db.session.add(dp)
            
        db.session.commit()
        print("Orphan fix complete.")

if __name__ == '__main__':
    fix_orphans()
