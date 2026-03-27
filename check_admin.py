import sys
sys.path.append('.')
from app import app, db
from models import User

with app.app_context():
    admins = User.query.filter_by(user_type='admin').all()
    print(f"Found {len(admins)} admins:")
    for a in admins:
        print(f"- {a.name} ({a.email})")
