import sys
sys.path.append('.')
from app import app, db
from models import User

def manual_insert():
    with app.app_context():
        u = User(name='Script Test', email='script.test@fail.com', phone='123', user_type='customer')
        u.set_password('password')
        db.session.add(u)
        db.session.commit()
        print(f"Inserted user ID: {u.id}")

if __name__ == '__main__':
    manual_insert()
