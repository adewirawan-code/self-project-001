"""
Application Factory for the Raising Star Flask application.
This module creates and configures the Flask application instance.
"""

from flask import Flask
from config import Config
from app.extensions import db, login  # Import from extensions module
from app.routes import admin_bp # Import admin blueprint
from flask_login import LoginManager
from app.models.user import User

# Register blueprints
# app.register_blueprint(admin_bp)
"""
def create_app(config_class=Config):
   
    Create and configure the Flask application.
    
    Args:
        config_class: Configuration class to use for the app
        
    Returns:
        Flask: The configured Flask application instance
    
    # Create Flask application instance
    app = Flask(__name__)
    
    # Load configuration from the specified class
    app.config.from_object(config_class)
    
    # Initialize extensions with the app instance
    initialize_extensions(app)
    
    # Configure login manager
    login.login_view = 'views.login'
    login.login_message_category = 'info'

    # Register blueprints
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Add test route
    add_test_route(app)
    
    return app
"""
def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    # Initialize extensions
    db.init_app(app)
    
    # Initialize Login Manager
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Import and register blueprints
    from app.routes.admin import admin_bp
    app.register_blueprint(admin_bp)
    
    return app

def initialize_extensions(app):
    """
    Initialize all Flask extensions with the application.
    
    Args:
        app (Flask): The Flask application instance
    """
    # Initialize SQLAlchemy
    db.init_app(app)
    
    # Initialize Login Manager
    login.init_app(app)
    
    # Configure user loader callback
    from app.models import User
    @login.user_loader
    def load_user(user_id):
        """
        Load user by ID for Flask-Login.
        
        Args:
            user_id (str): The user ID to load
            
        Returns:
            User: The User object or None if not found
        """
        return User.query.get(int(user_id))

def register_blueprints(app):
    """
    Register all blueprints with the application.
    
    Args:
        app (Flask): The Flask application instance
    """
    try:
        # Register main views blueprint
        from app.views import bp as views_bp
        app.register_blueprint(views_bp)
        
        # Register admin blueprint
        from app.views.admin import admin_bp
        app.register_blueprint(admin_bp)
        
    except ImportError as e:
        # Handle import errors gracefully during app creation
        print(f"Warning: Could not import blueprints: {e}")
        print("This might be normal during database initialization.")
    
    except ValueError as e:
        # Handle blueprint registration errors
        if "already registered" in str(e):
            print("Warning: Blueprint already registered.")
        else:
            print(f"Error registering blueprint: {e}")

def register_error_handlers(app):
    """
    Register custom error handlers for the application.
    
    Args:
        app (Flask): The Flask application instance
    """
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 Not Found errors."""
        from flask import render_template
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 Internal Server errors."""
        from flask import render_template
        db.session.rollback()
        return render_template('errors/500.html'), 500

def add_test_route(app):
    """
    Add a basic test route to verify the application is working.
    
    Args:
        app (Flask): The Flask application instance
    """
    @app.route('/health')
    def health_check():
        """Basic health check endpoint."""
        return {'status': 'healthy', 'message': 'Raising Star application is running'}

# Export the create_app function as the main entry point
__all__ = ['create_app', 'db', 'login']