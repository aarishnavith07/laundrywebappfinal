import requests
from bs4 import BeautifulSoup

session = requests.Session()

# Get the registration page to extract the CSRF token
response = session.get('http://127.0.0.1:8000/register')

if response.status_code == 404:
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
        'name': 'Test Provider',
        'email': 'newmail@test.com',
        'phone': '9876543210',
        'password': 'password123',
        'confirm_password': 'password123',
        'user_type': 'provider',
        'submit': 'Register'
    }

    res = session.post('http://127.0.0.1:8000/auth/register', data=data)
    
    soup2 = BeautifulSoup(res.text, 'html.parser')
    alerts = soup2.find_all('div', attrs={'role': 'alert'})
    print("Alerts:", [a.text.strip() for a in alerts])
    if not alerts:
        print("Page text snippet:", res.text[-500:])
