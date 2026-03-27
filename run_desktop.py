import os
import sys
import time
import threading
import webbrowser
import engineio.async_drivers.threading
import simple_websocket
from app import app, db, socketio

def start_server():
    with app.app_context():
        db.create_all()
    # Using 127.0.0.1 and port 8000 matching the current implementation
    socketio.run(app, host='127.0.0.1', port=8000, allow_unsafe_werkzeug=True, use_reloader=False)

if __name__ == '__main__':
    # Print out status
    print("Starting LaundryLink Local Server...")
    
    # Run the server in a separate daemon thread
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Wait for the server to securely start
    print("Initializing components...")
    time.sleep(2)
    
    # Open default browser with the app's local address
    url = "http://localhost:8000"
    print(f"Opening application at {url}...")
    webbrowser.open(url)
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down the LaundryLink server.")
        sys.exit(0)
