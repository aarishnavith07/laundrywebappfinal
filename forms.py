from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
import re

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(message="Please enter a valid email address.")])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[
        DataRequired(), 
        Email(message="Invalid or non-existent email domain. Please use a real email.")
    ])
    phone = StringField('Phone Number', validators=[DataRequired(), Length(min=10, max=20)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])

    def validate_email(self, field):
        # Basic regex check to ensure it doesn't just pass the simple validator
        # and has a legitimate looking structure
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, field.data):
            raise ValidationError('This email format is not recognized. Please provide a standard email.')
        
        # Prevent common "fake" patterns
        fake_patterns = ['test@', 'example@', 'fake@', 'none@', 'asdf@']
        if any(pattern in field.data.lower() for pattern in fake_patterns):
            raise ValidationError('Please provide a legitimate, non-placeholder email address.')
    user_type = SelectField('Register As', choices=[
        ('customer', 'Customer'), 
        ('provider', 'Service Provider'), 
        ('delivery', 'Delivery Partner')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')

class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm New Password', validators=[DataRequired(), EqualTo('new_password')])
    submit = SubmitField('Update Password')
