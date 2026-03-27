from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Order, User, Provider, DeliveryPersonnel
from sqlalchemy import func
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.user_type != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('index'))
        
    # Stats
    total_orders = Order.query.count()
    total_customers = User.query.filter_by(user_type='customer').count()
    total_providers = Provider.query.count()
    total_delivery = DeliveryPersonnel.query.count()
    
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(10).all()
    
    # Simple revenue (sum of total_amount)
    revenue = db.session.query(func.sum(Order.total_amount)).scalar() or 0.0
    
    return render_template('admin/dashboard.html', 
                           stats={
                               'orders': total_orders,
                               'customers': total_customers,
                               'providers': total_providers,
                               'delivery': total_delivery,
                               'revenue': revenue
                           },
                           orders=recent_orders,
                           now=datetime.now())
