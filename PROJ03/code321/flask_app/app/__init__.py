from flask import Flask
from flask_pymongo import PyMongo
from flask_login import LoginManager
from config import Config

# Create extensions instances
mongo = PyMongo()
login = LoginManager()
login.login_view = 'views.login' # This tells Flask-Login the view that handles login

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with the app instance
    mongo.init_app(app)
    login.init_app(app) # Initialize Flask-Login

    # This callback is used to reload the user object from the user ID stored in the session.
    # We will write this function in the next step.
    from app.models import User
    @login.user_loader
    def load_user(user_id):
        return User.find_by_id(user_id)

    # Register blueprints (we will create the 'views' blueprint next)
    from app.views import bp as views_bp
    app.register_blueprint(views_bp)

    return app
