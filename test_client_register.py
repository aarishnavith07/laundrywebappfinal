import sys
sys.path.append('.')
from app import app, db
from models import User

with app.app_context():
    # Remove test user if it exists to ensure a fresh test
    db.session.query(User).filter_by(email='test_test2@test.com').delete()
    db.session.commit()

client = app.test_client()
with app.app_context():
    print("Pre-test DB size:", User.query.count())

# First get to fetch CSRF token
response = client.get('/auth/register')
from bs4 import BeautifulSoup
soup = BeautifulSoup(response.data, 'html.parser')
csrf_token = soup.find('input', {'name': 'csrf_token'})

data = {
    'name': 'Test Registration',
    'email': 'test_test2@test.com',
    'phone': '1234567890',
    'password': 'password123',
    'confirm_password': 'password123',
    'user_type': 'provider',
    'submit': 'Register'
}
if csrf_token:
    data['csrf_token'] = csrf_token['value']

# Now POST
response2 = client.post('/auth/register', data=data, follow_redirects=True)
print("Response text length:", len(response2.data))
soup2 = BeautifulSoup(response2.data, 'html.parser')
alerts = soup2.find_all(class_='alert')
print("Alerts:")
for a in alerts:
    print(a.text.strip())

with app.app_context():
    print("Post-test DB size:", User.query.count())
    u = User.query.filter_by(email='test_test2@test.com').first()
    if u:
        print("User found! ID:", u.id, "Type:", u.user_type)
    else:
        print("User not found in DB!")
