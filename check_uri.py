import sys
import os
sys.path.append('.')
from app import app
with app.app_context():
    print(f"DB URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print(f"ABS PATH: {os.path.abspath('instance/laundry.db')}")
