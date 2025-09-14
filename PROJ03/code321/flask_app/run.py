"""
Main entry point for the Raising Star Flask application.
"""

from app import create_app
import logging
import os
from logging_config import AuditLogger
from logging.handlers import RotatingFileHandler

logger = logging.getLogger(__name__)    # Create a logger instance

# Create the application instance
app = create_app()

logging.basicConfig(
    filename='/tmp/user_auth.log',   # Log file name (relative to your working directory)
    level=logging.DEBUG,        # Minimum log level
    format='%(asctime)s %(levelname)s %(name)s: %(message)s'
)

# Example: Enable logging, set to DEBUG, store in 'logs', max 10 MB per file
audit_logger = AuditLogger(
    enabled=True,
    log_level='DEBUG',
    log_folder='logs',
    max_mb=10
)

if __name__ == '__main__':
    # Get host and port from environment variables or use defaults
    import os
    host = os.environ.get('FLASK_RUN_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_RUN_PORT', 5001))
    
    # Run the application
    app.run(host=host, port=port, debug=True)