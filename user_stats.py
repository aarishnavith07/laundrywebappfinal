import sys
sys.path.append('.')
from app import app, db
from models import User
from sqlalchemy import func

with app.app_context():
    counts = db.session.query(User.user_type, func.count(User.id)).group_by(User.user_type).all()
    print("User types and counts:")
    for utype, count in counts:
        print(f"- {utype}: {count}")
