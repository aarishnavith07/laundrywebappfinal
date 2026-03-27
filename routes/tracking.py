from flask import Blueprint, render_template, jsonify, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Order, OrderTracking, DeliveryPersonnel, PickupDeliveryTask
from datetime import datetime

tracking_bp = Blueprint('tracking', __name__)

@tracking_bp.route('/track/<int:order_id>')
@login_required
def track_order(order_id):
    order = Order.query.get_or_404(order_id)
    if order.customer_id != current_user.id and current_user.user_type not in ['provider', 'delivery', 'admin']:
        flash('Access denied', 'danger')
        return redirect(url_for('index'))
        
    tracking_history = OrderTracking.query.filter_by(order_id=order.id).order_by(OrderTracking.timestamp.asc()).all()
    return render_template('customer/track_order.html', order=order, history=tracking_history)

@tracking_bp.route('/api/status/<int:order_id>')
@login_required
def get_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    # Basic permission check
    if order.customer_id != current_user.id and current_user.user_type not in ['provider', 'delivery', 'admin']:
         return jsonify({'error': 'Unauthorized'}), 403
         
    return jsonify({
        'status': order.status,
        'updated_at': order.updated_at.isoformat(),
        'history': [{'status': t.status, 'timestamp': t.timestamp.isoformat(), 'notes': t.notes} for t in order.tracking_updates]
    })

# --- DELIVERY ROUTES ---

@tracking_bp.route('/delivery/dashboard')
@login_required
def delivery_dashboard():
    if current_user.user_type != 'delivery':
        return redirect(url_for('index'))
        
    # Get delivery profile
    delivery_person = DeliveryPersonnel.query.filter_by(user_id=current_user.id).first()
    if not delivery_person:
        # Create profile if not exists (quick fix for demo)
        delivery_person = DeliveryPersonnel(user_id=current_user.id, vehicle_type='Bike')
        db.session.add(delivery_person)
        db.session.commit()
    
    # Get assigned tasks (simplified: getting orders that are ready for pickup or delivery)
    # Filter by the delivery person's provider if they are linked to one
    statusList = ['Pickup Scheduled', 'Out for Pickup', 'Picked Up', 'Out for Delivery']
    if delivery_person.provider_id:
        assigned_orders = Order.query.filter(
            Order.status.in_(statusList),
            Order.provider_id == delivery_person.provider_id
        ).all()
    else:
        assigned_orders = Order.query.filter(Order.status.in_(statusList)).all()
    
    return render_template('delivery/dashboard.html', orders=assigned_orders)

@tracking_bp.route('/delivery/update/<int:order_id>', methods=['POST'])
@login_required
def update_delivery_status(order_id):
    if current_user.user_type != 'delivery':
        return jsonify({'error': 'Unauthorized'}), 403
        
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    
    if new_status:
        order.status = new_status
        # Add tracking
        track = OrderTracking(
            order_id=order.id, 
            status=new_status, 
            updated_by=current_user.id,
            notes='Updated by delivery personnel'
        )
        db.session.add(track)
        db.session.commit()
        
        # Notify via Socket.IO
        from app import socketio
        socketio.emit('order_update', {'order_id': order.id, 'status': new_status})
        
    flash(f'Order updated to {new_status}', 'success')
    return redirect(url_for('tracking.delivery_dashboard'))
