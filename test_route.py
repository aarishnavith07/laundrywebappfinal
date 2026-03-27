import sys
sys.path.append('.')
from app import app, db
from models import User

def test_route_persistence():
    with app.test_client() as client:
        # We need a CSRF token if enabled, but let's see if we can just post
        data = {
            'name': 'Route Test',
            'email': 'route.test@persis.com',
            'phone': '9999999999',
            'user_type': 'customer',
            'password': 'password123',
            'confirm_password': 'password123'
        }
        # Disable CSRF for testing
        app.config['WTF_CSRF_ENABLED'] = False
        response = client.post('/auth/register', data=data, follow_redirects=True)
        print(f"Status: {response.status_code}")
        print(f"Final URL: {response.request.url}")
        
        # Check if in DB
        with app.app_context():
            user = User.query.filter_by(email='route.test@persis.com').first()
            if user:
                print(f"User FOUND in DB: {user.id}")
            else:
                print("User NOT FOUND in DB.")

if __name__ == '__main__':
    test_route_persistence()
