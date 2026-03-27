import requests
from bs4 import BeautifulSoup

session = requests.Session()

# Get the registration page to extract the CSRF token
response = session.get('http://127.0.0.1:8000/auth/register')
soup = BeautifulSoup(response.text, 'html.parser')
csrf_token = soup.find('input', {'name': 'csrf_token'})

if not csrf_token:
    print("Could not find CSRF token.")
    print(response.text)
else:
    csrf_token_value = csrf_token['value']
    print(f"Got CSRF token: {csrf_token_value}")

    # Submit registration
    data = {
        'csrf_token': csrf_token_value,
        'name': 'Test Provider',
        'email': 'newmail@test.com',
        'phone': '9876543210',
        'password': 'password123',
        'confirm_password': 'password123',
        'user_type': 'provider',
        'submit': 'Register'
    }

    res = session.post('http://127.0.0.1:8000/auth/register', data=data)
    if 'Login' in res.text and 'Registration successful' in res.text:
        print("Registration successful!")
    else:
        print("Registration failed.")
        soup2 = BeautifulSoup(res.text, 'html.parser')
        alerts = soup2.find_all(class_='alert')
        for alert in alerts:
            print(alert.text.strip())
