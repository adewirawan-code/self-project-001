"""
Main entry point for the Raising Star Flask application.
"""

from app import create_app
import logging

# Create the application instance
app = create_app()

logging.basicConfig(
    filename='user_auth.log',   # Log file name (relative to your working directory)
    level=logging.DEBUG,        # Minimum log level
    format='%(asctime)s %(levelname)s %(name)s: %(message)s'
)

if __name__ == '__main__':
    # Get host and port from environment variables or use defaults
    import os
    host = os.environ.get('FLASK_RUN_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_RUN_PORT', 5001))
    
    # Run the application
    app.run(host=host, port=port, debug=True)