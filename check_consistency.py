import sys
import traceback
sys.path.append('.')
from app import app, db
from models import *

def check_tables():
    with app.app_context():
        # Check all tables
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        print(f"Tables in DB: {tables}")
        
        # Check columns for User table as a sample
        if 'users' in tables:
            columns = [c['name'] for c in inspector.get_columns('users')]
            print(f"Columns in 'users': {columns}")
            
        # Try a simple query
        try:
            user_count = User.query.count()
            print(f"User count: {user_count}")
        except Exception as e:
            print(f"Error querying User: {e}")
            
        # Try to query Order
        try:
            order_count = Order.query.count()
            print(f"Order count: {order_count}")
        except Exception as e:
            print(f"Error querying Order: {e}")

if __name__ == '__main__':
    check_tables()
