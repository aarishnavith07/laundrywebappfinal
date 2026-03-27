import sys
sys.path.append('.')
from app import app, db
from models import User

with app.app_context():
    print("DB URL:", app.config['SQLALCHEMY_DATABASE_URI'])
    user = User(
        name='Aarish Test Context',
        email='aarish.context@test.com',
        phone='1234567890',
        user_type='customer'
    )
    user.set_password('password')
    db.session.add(user)
    db.session.commit()
    print("User inserted with ID:", user.id)
