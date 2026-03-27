# LaundryLink - Peer-to-Peer Laundry Service

A complete web application for managing laundry services, including customer ordering, provider management, and delivery tracking.

## Features
- **Customer Portal**: Browse providers, book pickups, track orders real-time.
- **Provider Dashboard**: Manage services, prices, and incoming orders.
- **Delivery App**: View tasks, update status, navigate to locations.
- **Admin Panel**: Overview of system statistics.

## Tech Stack
- **Frontend**: HTML5, Tailwind CSS, Vanilla JS
- **Backend**: Python (Flask), SQLAlchemy, Flask-Login
- **Database**: SQLite (default) or MySQL/PostgreSQL

## Setup Instructions

### 1. Install Dependencies
Ensure you have Python installed.
```bash
cd laundry-app
pip install -r requirements.txt
```

### 2. Initialize Database
The application will automatically create the `laundry.db` SQLite database on the first run.
Model definitions are in `models.py`.

### 3. Run the Application
```bash
python app.py
```
The server will start at `http://127.0.0.1:8000`.

## User Roles & Testing
To test the different flows, register new users with the following roles:
1. **Customer**: To place orders.
2. **Service Provider**: To create services (Wash, Dry, etc.) and accept orders.
    - *Note*: After registering as a provider, go to "Manage Services" to add at least one service so customers can see you.
3. **Delivery Partner**: To view pickup/delivery tasks.
    - *Note*: Delivery tasks appear when orders are in "Pickup Scheduled" or "Out for Delivery" states.

## Project Structure
- `app.py`: Entry point
- `models.py`: Database schema
- `routes/`: Blueprint controllers (auth, orders, tracking, admin)
- `templates/`: HTML templates (Jinja2)
- `static/`: CSS, JS, Images

## License
MIT
