from flask import Flask
from config import Config
from app.extensions import db, login  # Changed import location

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with the app instance
    db.init_app(app)
    login.init_app(app)
    login.login_view = 'views.login'

    # User loader callback
    from app.models import User
    @login.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from PROJ03.code321.flask_app.app.views.__init2__ import bp as views_bp
    app.register_blueprint(views_bp)
    
    from PROJ03.code321.flask_app.app.views.admin2 import admin_bp
    app.register_blueprint(admin_bp)

    return app
