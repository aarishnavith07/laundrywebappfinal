# LaundryLink Project Documentation

## 1. Introduction
LaundryLink is a complete, peer-to-peer web application designed to seamlessly manage laundry services. It bridges the gap between customers looking for laundry services, service providers handling the laundry, delivery personnel moving garments, and administrators overseeing the platform.

## 2. Core Features
The platform offers dedicated interfaces and functionalities based on user roles:

### Customer Portal
- Browse nearby or platform-registered service providers.
- Create multi-service orders (e.g., Wash, Dry, Iron) and set quantities.
- Schedule pickup and delivery slots with multiple saved addresses.
- View real-time tracking updates of placed orders.
- Provide post-completion reviews.

### Provider Dashboard
- Define business profiles, service areas, and add specific services (e.g., Wash, Fold, Dry Clean) with unit pricing.
- Receive customer orders and either accept, process, or update their current laundry status.
- View automated revenue analytics, order statistics, and dashboard charts.
- Assign delivery personnel for pickup and drops.

### Delivery Interface
- Log in to view tasks assigned by providers for pickup and delivery.
- Update order movement status (e.g., "Out for Pickup", "Picked Up", "Out for Delivery", "Delivered").
- Manage real-time route updates and confirmations.

### Admin Panel
- Comprehensive bird's-eye view over platform data: total orders, registered customers, total providers, active delivery personnel, and platform revenue.
- View recent transactions and audit platform activities.

## 3. Technology Stack
- **Frontend**: HTML5, Tailwind CSS, Vanilla JS, Jinja2 Templates
- **Backend**: Python (Flask framework)
- **Database**: SQLite (Default development database) with SQLAlchemy ORM. Compatible with MySQL/PostgreSQL.
- **Extensions**: Flask-Login (Authentication), Flask-Migrate (Database versioning), Flask-SocketIO (Real-time updates, if applicable).

## 4. Application Architecture
The application is structured into a modular Flask architecture to isolate responsibilities:

- `app.py`: The entry point configuring extensions (SQLAlchemy, LoginManager, SocketIO, Migrate) and registering routing blueprints.
- `models.py`: Defines the complete database schema via SQLAlchemy objects.
- `routes/`: Contains controllers to handle different subdomains logically.
  - `auth.py`: User registration, login, logout loops, and OAuth (if requested).
  - `orders.py`: The major domain dealing with customer order creation, provider service definitions, updates, and analytics.
  - `tracking.py`: Allows real-time tracking pages where users can see historical state changes.
  - `admin.py`: Restricts analytical rendering to user objects possessing the 'admin' tag.
- `templates/`: Houses dynamic Jinja2 views including `customer/`, `provider/`, `admin/`, and `auth/`.
- `config.py`: Injects environmental and secret variables securely.

## 5. Database Schema Details
The `models.py` schema encapsulates the business logic entirely.
1. **User**: Baseline entity storing common credentials, contact details, and `user_type`.
2. **Address**: Geolocation entities belonging directly to users.
3. **Provider**: Specialized profile extending a User, recording business name, service areas, and reviews.
4. **Service**: Granular laundry service types defined by Providers.
5. **DeliveryPersonnel**: Linked to either specific providers or global pools.
6. **Order**: The core transaction joining Customer, Provider, Pickup/Delivery address, time slots, and payment lifecycle tags.
7. **OrderItem**: Line-items denoting what services a customer bought in a specific order.
8. **OrderTracking**: An immutable audit log reflecting when and who shifted a laundry order's phase.
9. **PickupDeliveryTask**: Abstract instances representing the action of logistics required by orders.
10. **Review, Notification, Chat**: Community interaction models facilitating feedback and cross-communication.

## 6. Setup and Installation

### Step 1: Clone and Move to Directory
```bash
git clone <repository_url>
cd laundry-app
```

### Step 2: Install Dependencies
It is highly recommended to use a virtual environment.
```bash
python -m venv venv
venv\Scripts\activate   # On Windows
pip install -r requirements.txt
```

### Step 3: Run the Application
The app will auto-create the default SQLite database (`instance/laundry.db`) upon first execution.
```bash
python app.py
```
The server binds to `http://127.0.0.1:8000`. Navigate to the browser to begin testing.

---
*Generated automatically by Antigravity*
