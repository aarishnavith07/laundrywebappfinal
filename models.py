from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    user_type = db.Column(db.String(20), nullable=False)  # 'customer', 'provider', 'delivery', 'admin'
    phone = db.Column(db.String(20))
    profile_pic = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.now)

    # Relationships
    addresses = db.relationship('Address', backref='user', lazy=True)
    provider_profile = db.relationship('Provider', backref='user', uselist=False, lazy=True)
    delivery_profile = db.relationship('DeliveryPersonnel', backref='user', uselist=False, lazy=True)
    # Corrected relationships for orders: separate for customer and provider
    customer_orders = db.relationship('Order', foreign_keys='Order.customer_id', backref='customer', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Address(db.Model):
    __tablename__ = 'addresses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    address_line = db.Column(db.String(255), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    zip_code = db.Column(db.String(20), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    is_default = db.Column(db.Boolean, default=False)

class Provider(db.Model):
    __tablename__ = 'providers'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    business_name = db.Column(db.String(150), nullable=False)
    service_area = db.Column(db.String(255))  # e.g., 'New York, Brooklyn' or ZIP codes
    rating = db.Column(db.Float, default=0.0)
    total_reviews = db.Column(db.Integer, default=0)
    
    services = db.relationship('Service', backref='provider', lazy=True)
    personnel = db.relationship('DeliveryPersonnel', backref='provider', lazy=True)
    provider_orders = db.relationship('Order', foreign_keys='Order.provider_id', backref='provider', lazy=True)

class Service(db.Model):
    __tablename__ = 'services'
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('providers.id'), nullable=False)
    service_name = db.Column(db.String(100), nullable=False)  # Wash, Dry, Iron, etc.
    price_per_kg = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    turnaround_time = db.Column(db.String(50))  # e.g., '24 hours'

class DeliveryPersonnel(db.Model):
    __tablename__ = 'delivery_personnel'
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('providers.id')) # Can be linked to a specific provider or independent (if provider_id is null)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    vehicle_type = db.Column(db.String(50))
    is_available = db.Column(db.Boolean, default=True)
    
    tasks = db.relationship('PickupDeliveryTask', backref='personnel', lazy=True)

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    provider_id = db.Column(db.Integer, db.ForeignKey('providers.id'), nullable=False)
    pickup_address_id = db.Column(db.Integer, db.ForeignKey('addresses.id'), nullable=False)
    delivery_address_id = db.Column(db.Integer, db.ForeignKey('addresses.id'), nullable=False)
    
    pickup_date = db.Column(db.Date, nullable=False)
    pickup_time_slot = db.Column(db.String(50), nullable=False)
    delivery_date = db.Column(db.Date) # Estimated
    delivery_time_slot = db.Column(db.String(50)) # Specified by provider
    
    status = db.Column(db.String(50), default='Order Placed')
    total_amount = db.Column(db.Float, default=0.0)
    payment_method = db.Column(db.String(50), default='COD')
    payment_status = db.Column(db.String(50), default='Pending')
    
    # Snapshots for reflecting user data directly in DB
    snapshot_name = db.Column(db.String(100))
    snapshot_email = db.Column(db.String(120))
    snapshot_address = db.Column(db.String(500))
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    items = db.relationship('OrderItem', backref='order', lazy=True)
    tracking_updates = db.relationship('OrderTracking', backref='order', lazy=True)
    tasks = db.relationship('PickupDeliveryTask', backref='order', lazy=True)
    chat_messages = db.relationship('Chat', backref='order', lazy=True)

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)
    garment_type = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False) # Snapshot of price at time of order

class OrderTracking(db.Model):
    __tablename__ = 'order_tracking'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    updated_by = db.Column(db.Integer, db.ForeignKey('users.id')) # User ID of who updated it
    timestamp = db.Column(db.DateTime, default=datetime.now)
    notes = db.Column(db.Text)
    location = db.Column(db.String(255))

class PickupDeliveryTask(db.Model):
    __tablename__ = 'pickups_deliveries'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    personnel_id = db.Column(db.Integer, db.ForeignKey('delivery_personnel.id'))
    task_type = db.Column(db.String(20), nullable=False) # 'pickup' or 'delivery'
    scheduled_time = db.Column(db.DateTime)
    completed_time = db.Column(db.DateTime)
    proof_photo = db.Column(db.String(255))
    signature = db.Column(db.String(255)) # Path to signature image
    status = db.Column(db.String(20), default='Pending') # Pending, Assigned, In Progress, Completed

class Review(db.Model):
    __tablename__ = 'reviews'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.String(255), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

class Chat(db.Model):
    __tablename__ = 'chats'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.now)
