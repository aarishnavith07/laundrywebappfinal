import sys
import traceback
sys.path.append('.')
from app import app, db
from models import User

try:
    with app.app_context():
        print("DB URL:", app.config['SQLALCHEMY_DATABASE_URI'])
        # Check if table exists
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        print("Tables:", inspector.get_table_names())
        
        user = User(
            name='Aarish Test Debug',
            email='aarish.debug@test.com',
            phone='1234567890',
            user_type='customer'
        )
        user.set_password('password')
        db.session.add(user)
        db.session.commit()
        print("User inserted with ID:", user.id)
except Exception:
    traceback.print_exc()
