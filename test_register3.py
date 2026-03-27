import requests
from bs4 import BeautifulSoup
from datetime import datetime

session = requests.Session()

# Get the registration page to extract the CSRF token
response = session.get('http://127.0.0.1:8000/auth/register')
soup = BeautifulSoup(response.text, 'html.parser')
csrf_token = soup.find('input', {'name': 'csrf_token'})

if not csrf_token:
    print("Could not find CSRF token.")
else:
    csrf_token_value = csrf_token['value']
    print(f"Got CSRF token: {csrf_token_value}")

    data = {
        'csrf_token': csrf_token_value,
        'name': 'Aarish',
        'email': 'unique_aarish_' + str(datetime.now().timestamp()) + '@gmail.com',  # Unique email
        'phone': '06280388234',
        'password': 'password123',
        'confirm_password': 'password123',
        'user_type': 'provider',
        'submit': 'Register'
    }

    res = session.post('http://127.0.0.1:8000/auth/register', data=data)
    
    if res.url == 'http://127.0.0.1:8000/auth/login':
        print("Registration successful! Redirected to login page.")
        # Actually parse the login page to see if there's a flash message
        soup3 = BeautifulSoup(res.text, 'html.parser')
        messages = soup3.find_all(lambda tag: tag.has_attr('class') and any('alert' in c for c in tag['class']))
        print("Messages on login page:", [m.text.strip() for m in messages])
    else:
        soup2 = BeautifulSoup(res.text, 'html.parser')
        alerts = soup2.find_all(lambda tag: tag.has_attr('class') and any('alert' in c for c in tag['class']))
        print("Alerts:", [a.text.strip() for a in alerts])
