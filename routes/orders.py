from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import db, Order, User, Provider, Service, Address, OrderItem, OrderTracking
from datetime import datetime
from forms import FlaskForm 
# We might need specific forms for Order/Service, defining them inline or in specific file is cleaner. 
# For now, handling basic form logic manually for complex order forms is often easier.

orders_bp = Blueprint('orders', __name__)

# --- CUSTOMER ROUTES ---

@orders_bp.route('/dashboard')
@login_required
def customer_dashboard():
    if current_user.user_type != 'customer':
        return redirect(url_for('index')) # or appropriate dashboard
        
    orders = Order.query.filter_by(customer_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('customer/dashboard.html', orders=orders)

@orders_bp.route('/create_order', methods=['GET', 'POST'])
@login_required
def create_order():
    if current_user.user_type != 'customer':
        flash('Only customers can place orders.', 'warning')
        return redirect(url_for('index'))

    if request.method == 'POST':
        # logic to handle multi-step form submission
        # Expected data: provider_id, pickup_address_id, delivery_address_id, pickup_date, items (json)
        
        provider_id = request.form.get('provider_id')
        pickup_address_id = request.form.get('pickup_address_id')
        delivery_address_id = request.form.get('delivery_address_id')
        
        if not pickup_address_id or not delivery_address_id:
            flash('Please select an address for pickup and delivery.', 'warning')
            return redirect(url_for('orders.create_order'))
            
        # Simplified creation for demo:
        try:
            pickup_address = Address.query.get(pickup_address_id)
            address_str = f"{pickup_address.address_line}, {pickup_address.city}, {pickup_address.state} {pickup_address.zip_code}" if pickup_address else ""
            
            new_order = Order(
                customer_id=current_user.id,
                snapshot_name=current_user.name,
                snapshot_email=current_user.email,
                snapshot_address=address_str,
                provider_id=provider_id,
                pickup_address_id=pickup_address_id,
                delivery_address_id=delivery_address_id,
                pickup_date=datetime.strptime(request.form.get('pickup_date'), '%Y-%m-%d'),
                pickup_time_slot=request.form.get('pickup_time'),
                status='Order Placed',
                total_amount=float(request.form.get('total_amount')),
                payment_method=request.form.get('payment_method')
            )
            db.session.add(new_order)
            db.session.flush() # Get ID
            
            # Add Items
            service_ids = request.form.getlist('service_ids')
            for service_id in service_ids:
                service = Service.query.get(int(service_id))
                qty = float(request.form.get(f'qty_{service_id}', 1.0))
                
                if service:
                    item = OrderItem(
                        order_id=new_order.id,
                        service_id=service.id,
                        garment_type=service.service_name, # Storing service name here for simplicity
                        quantity=qty,
                        price=service.price_per_kg # Storing unit price
                    )
                    db.session.add(item)
            
            # Add initial tracking
            tracking = OrderTracking(
                order_id=new_order.id,
                status='Order Placed',
                updated_by=current_user.id,
                notes='Order created by customer'
            )
            db.session.add(tracking)
            
            db.session.commit()
            flash('Order placed successfully!', 'success')
            return redirect(url_for('orders.customer_dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error placing order: {str(e)}', 'danger')
            
    # GET: Show providers and services
    providers = Provider.query.all()
    user_addresses = Address.query.filter_by(user_id=current_user.id).all()
    return render_template('customer/create_order.html', providers=providers, addresses=user_addresses)

@orders_bp.route('/add_address', methods=['GET', 'POST'])
@login_required
def add_address():
    if request.method == 'POST':
        address_line = request.form.get('address_line')
        city = request.form.get('city')
        state = request.form.get('state')
        zip_code = request.form.get('zip_code')
        is_default = request.form.get('is_default') == 'on'
        
        # If set as default, unset others first
        if is_default:
            existing_defaults = Address.query.filter_by(user_id=current_user.id, is_default=True).all()
            for addr in existing_defaults:
                addr.is_default = False
        
        new_address = Address(
            user_id=current_user.id,
            address_line=address_line,
            city=city,
            state=state,
            zip_code=zip_code,
            is_default=is_default
        )
        db.session.add(new_address)
        db.session.commit()
        flash('Address added successfully!', 'success')
        
        next_page = request.form.get('next')
        return redirect(next_page or url_for('orders.create_order'))
        
    return render_template('customer/add_address.html')

# --- PROVIDER ROUTES ---

@orders_bp.route('/provider/dashboard')
@login_required
def provider_dashboard():
    if current_user.user_type != 'provider':
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
        
    provider = Provider.query.filter_by(user_id=current_user.id).first()
    
    if not provider:
         orders = []
         analytics = {
             'total': 0, 'pending': 0, 'completed': 0, 'revenue': 0,
             'chart_labels': [], 'chart_data': [], 'revenue_chart_data': []
         }
    else:
        orders = Order.query.filter_by(provider_id=provider.id).order_by(Order.created_at.desc()).all()
        
        # Calculate Analytics
        total_orders = len(orders)
        completed_orders = sum(1 for o in orders if o.status == 'Delivered')
        pending_orders = total_orders - completed_orders
        total_revenue = sum(o.total_amount for o in orders)
        
        analytics = {
            'total': total_orders,
            'pending': pending_orders,
            'completed': completed_orders,
            'revenue': total_revenue
        }

        # Dynamic Chart Data based on past 7 days
        from datetime import datetime, timedelta
        
        chart_labels = []
        chart_data = []
        revenue_chart_data = []
        
        today = datetime.now().date()
        for i in range(6, -1, -1):
            day = today - timedelta(days=i)
            chart_labels.append(day.strftime('%b %d'))
            day_orders = [o for o in orders if o.created_at and o.created_at.date() == day]
            chart_data.append(len(day_orders))
            revenue_chart_data.append(sum(o.total_amount for o in day_orders))
            
        analytics['chart_labels'] = chart_labels
        analytics['chart_data'] = chart_data
        analytics['revenue_chart_data'] = revenue_chart_data
        
    return render_template('provider/dashboard.html', orders=orders, analytics=analytics)

@orders_bp.route('/provider/services', methods=['GET', 'POST'])
@login_required
def manage_services():
    if current_user.user_type != 'provider':
        return redirect(url_for('auth.login'))
        
    provider = Provider.query.filter_by(user_id=current_user.id).first()
    if not provider:
        # Quick messy fix to auto-create provider profile for testing
        provider = Provider(
            user_id=current_user.id, 
            business_name=f"{current_user.name}'s Laundry",
            service_area="Local Area"
        )
        db.session.add(provider)
        db.session.commit()

    if request.method == 'POST':
        service_name = request.form.get('service_name')
        price = request.form.get('price')
        
        new_service = Service(
            provider_id=provider.id,
            service_name=service_name,
            price_per_kg=float(price),
            description=request.form.get('description'),
            turnaround_time='24h'
        )
        db.session.add(new_service)
        db.session.commit()
        flash('Service added!', 'success')
        return redirect(url_for('orders.manage_services'))
        
    services = Service.query.filter_by(provider_id=provider.id).all()
    return render_template('provider/services.html', services=services)

@orders_bp.route('/provider/service/<int:service_id>/delete', methods=['POST'])
@login_required
def delete_service(service_id):
    if current_user.user_type != 'provider':
        flash('Unauthorized', 'danger')
        return redirect(url_for('index'))
        
    provider = Provider.query.filter_by(user_id=current_user.id).first()
    if not provider:
        return redirect(url_for('orders.provider_dashboard'))
        
    service = Service.query.get_or_404(service_id)
    if service.provider_id != provider.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('orders.manage_services'))
        
    db.session.delete(service)
    db.session.commit()
    flash('Service deleted successfully.', 'success')
    return redirect(url_for('orders.manage_services'))


@orders_bp.route('/order/<int:order_id>/update_status', methods=['POST'])
@login_required
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    # Check permissions (provider or delivery or admin)
    if current_user.user_type not in ['provider', 'delivery', 'admin']:
        flash('Unauthorized', 'danger')
        return redirect(url_for('index'))
        
    new_status = request.form.get('status')
    order.status = new_status
    
    # Add history
    track = OrderTracking(
        order_id=order.id,
        status=new_status,
        updated_by=current_user.id,
        notes=request.form.get('notes', f'Status updated to {new_status}')
    )
    db.session.add(track)
    db.session.commit()
    
    # Notify via Socket.IO
    from app import socketio
    socketio.emit('order_update', {'order_id': order.id, 'status': new_status})
    
    # Notify (placeholder)
    # send_notification(order.customer_id, f"Your order is now {new_status}")
    
    flash(f'Order updated to {new_status}', 'success')
    return redirect(request.referrer)

@orders_bp.route('/order/<int:order_id>/update_delivery', methods=['POST'])
@login_required
def update_delivery_schedule(order_id):
    order = Order.query.get_or_404(order_id)
    if current_user.user_type not in ['provider', 'admin']:
        flash('Unauthorized', 'danger')
        return redirect(url_for('index'))
        
    date_str = request.form.get('delivery_date')
    time_slot = request.form.get('delivery_time_slot')
    
    if date_str:
        order.delivery_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    if time_slot:
        order.delivery_time_slot = time_slot
        
    db.session.commit()
    flash('Delivery schedule updated.', 'success')
    return redirect(request.referrer)
