from flask import Flask, render_template
from flask_socketio import SocketIO
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config
from models import db, User

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Extensions
db.init_app(app)

# Enable Foreign Keys for SQLite
from sqlalchemy import event
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

with app.app_context():
    event.listen(db.engine, "connect", set_sqlite_pragma)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')
login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'
migrate = Migrate(app, db)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Import Blueprints
from routes.auth import auth_bp, oauth
from routes.orders import orders_bp
from routes.tracking import tracking_bp
from routes.admin import admin_bp
from routes.main import main_bp

oauth.init_app(app)

app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(orders_bp, url_prefix='/orders')
app.register_blueprint(tracking_bp, url_prefix='/tracking')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(main_bp)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    socketio.run(app, host='127.0.0.1', debug=True, port=8000, allow_unsafe_werkzeug=True) # Use 8000 for local dev
