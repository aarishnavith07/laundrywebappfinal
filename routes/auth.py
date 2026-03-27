from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from models import User, db
from forms import LoginForm, RegistrationForm, ChangePasswordForm
from authlib.integrations.flask_client import OAuth
import os

auth_bp = Blueprint('auth', __name__)
oauth = OAuth()

# Configure Google OAuth
google = oauth.register(
    name='google',
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'}
)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            # Redirect based on role
            if user.user_type == 'admin':
                return redirect(next_page or url_for('admin.dashboard'))
            elif user.user_type == 'provider':
                return redirect(next_page or url_for('orders.provider_dashboard'))
            elif user.user_type == 'delivery':
                return redirect(next_page or url_for('tracking.delivery_dashboard'))
            else:
                return redirect(next_page or url_for('orders.customer_dashboard'))
        flash('Invalid value email or password', 'danger')
    return render_template('auth/login.html', title='Login', form=form)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = RegistrationForm()
    if request.method == 'GET' and request.args.get('role'):
        role = request.args.get('role')
        if role in ['customer', 'provider', 'delivery']:
            form.user_type.data = role
            
    try:
        if form.validate_on_submit():
            if User.query.filter_by(email=form.email.data).first():
                flash('Email already registered. Please login.', 'warning')
                return redirect(url_for('auth.login'))
                
            user = User(
                name=form.name.data,
                email=form.email.data,
                phone=form.phone.data,
                user_type=form.user_type.data
            )
            from models import Provider, DeliveryPersonnel
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.flush() # Get user ID
            
            # Create profiles based on user type
            if user.user_type == 'provider':
                provider = Provider(
                    user_id=user.id,
                    business_name=f"{user.name}'s Laundry",
                    service_area="Default Area"
                )
                db.session.add(provider)
            elif user.user_type == 'delivery':
                personnel = DeliveryPersonnel(
                    user_id=user.id,
                    vehicle_type='Bike'
                )
                db.session.add(personnel)
                
            db.session.commit()
            flash('Registration successful! You can now log in.', 'success')
            return redirect(url_for('auth.login'))
        elif request.method == 'POST':
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f'{getattr(form, field).label.text}: {error}', 'danger')
    except Exception as e:
        db.session.rollback()
        print(f"Registration Error: {e}")
        flash('An error occurred during registration. Please try again.', 'danger')
        
    return render_template('auth/register.html', title='Register', form=form)

@auth_bp.route('/profile')
@login_required
def profile():
    return render_template('auth/profile.html', user=current_user)

@auth_bp.route('/google_login')
def google_login():
    redirect_uri = url_for('auth.google_callback', _external=True)
    return google.authorize_redirect(redirect_uri)

@auth_bp.route('/google/callback')
def google_callback():
    token = google.authorize_access_token()
    user_info = token.get('userinfo')
    
    if user_info:
        email = user_info['email']
        name = user_info['name']
        
        user = User.query.filter_by(email=email).first()
        if not user:
            # Auto-register new Google users
            user = User(
                name=name,
                email=email,
                user_type='customer'
            )
            user.set_password(os.urandom(24).hex()) # Secure random password
            db.session.add(user)
            db.session.commit()
            flash(f'Account created via Google! Welcome, {name}.', 'success')
        
        login_user(user)
        return redirect(url_for('index'))
    
    flash('Google authentication failed.', 'danger')
    return redirect(url_for('auth.login'))

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@auth_bp.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        if current_user.check_password(form.old_password.data):
            current_user.set_password(form.new_password.data)
            db.session.commit()
            flash('Your password has been updated.', 'success')
            return redirect(url_for('auth.profile'))
        else:
            flash('Invalid current password.', 'danger')
    return render_template('auth/change_password.html', form=form)

@auth_bp.route('/two_factor')
@login_required
def two_factor():
    return render_template('auth/two_factor.html')
