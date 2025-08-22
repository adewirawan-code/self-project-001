from app import create_app
import os

app = create_app()

if __name__ == '__main__':
    # Get the host from an environment variable, or default to '127.0.0.1'
    host = os.environ.get('FLASK_RUN_HOST', '0.0.0.0')
    # Get the port from an environment variable, or default to 5000
    port = int(os.environ.get('FLASK_RUN_PORT', 5001))
    
    # Run the application with the specified host and port
    app.run(host=host, port=port, debug=True)