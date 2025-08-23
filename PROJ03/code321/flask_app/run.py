"""
Main entry point for the Raising Star Flask application.
"""

from app import create_app

# Create the application instance
app = create_app()

if __name__ == '__main__':
    # Get host and port from environment variables or use defaults
    import os
    host = os.environ.get('FLASK_RUN_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_RUN_PORT', 5001))
    
    # Run the application
    app.run(host=host, port=port, debug=True)