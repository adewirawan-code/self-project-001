from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config
from app.views.admin import admin_bp 

# Create extensions instances
db = SQLAlchemy()
login = LoginManager()
login.login_view = 'views.login'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with the app instance
    db.init_app(app)
    login.init_app(app)

    # User loader callback remains the same
    from app.models import User
    @login.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from app.views import bp as views_bp
    app.register_blueprint(views_bp)

    # Register blueprints
    from app.views import bp as views_bp
    app.register_blueprint(views_bp)
    app.register_blueprint(admin_bp)  # Add this line

    return app
