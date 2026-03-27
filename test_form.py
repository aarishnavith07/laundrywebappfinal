import sys
sys.path.append('.')
from app import app, db
from models import User
from forms import RegistrationForm
from flask import Flask, request

def test_form_success():
    with app.app_context():
        # Mock request data
        data = {
            'name': 'Aarish Real',
            'email': 'aarish.real@gmail.com',
            'phone': '1234567890',
            'user_type': 'customer',
            'password': 'password123',
            'confirm_password': 'password123'
        }
        
        # Test validation manually
        with app.test_request_context(method='POST', data=data):
            form = RegistrationForm()
            form.process(formdata=request.form)
            # Remove csrf for this check
            del form.csrf_token
            if form.validate():
                print("Form VALIDATED.")
            else:
                print("Form FAILED validation.")
                print(f"Errors: {form.errors}")

if __name__ == '__main__':
    test_form_success()
