from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import sys

# Add current dir to path
sys.path.append(os.getcwd())

from models import User, Provider, DeliveryPersonnel

# Use absolute path to DB
db_path = os.path.abspath('instance/laundry.db')
engine = create_engine(f'sqlite:///{db_path}')
Session = sessionmaker(bind=engine)
session = Session()

def fix():
    print("Direct SQLAlchemy session fix starting...")
    # 1. Fix providers
    # Get all users with type provider
    users = session.query(User).filter(User.user_type == 'provider').all()
    for user in users:
        # Check if has profile
        p = session.query(Provider).filter(Provider.user_id == user.id).first()
        if not p:
            print(f"Creating profile for provider: {user.name}")
            p = Provider(user_id=user.id, business_name=f"{user.name}'s Laundry", service_area="Default Area")
            session.add(p)
            
    # 2. Fix delivery
    users = session.query(User).filter(User.user_type == 'delivery').all()
    for user in users:
        dp = session.query(DeliveryPersonnel).filter(DeliveryPersonnel.user_id == user.id).first()
        if not dp:
            print(f"Creating profile for delivery: {user.name}")
            dp = DeliveryPersonnel(user_id=user.id, vehicle_type='Bike')
            session.add(dp)
            
    session.commit()
    print("Fix complete.")

if __name__ == '__main__':
    fix()
