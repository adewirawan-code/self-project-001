from PROJ03.code321.flask_app.app.__init1__ import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

import hashlib # Add this import at the top of the file

class User(UserMixin, db.Model):
    """User model that maps to the tUser table from the original PHP app."""
    __tablename__ = 'tUser'

    userid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    roleid = db.Column(db.Integer, nullable=False)
    isLogin = db.Column(db.Boolean, default=False)

    def get_id(self):
        """Required by Flask-Login. Returns the userid."""
        return self.userid

    def set_password(self, password):
        """Sets a bcrypt hashed password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Validates a password against the stored hash."""
        #return check_password_hash(self.password_hash, password) v.1
         
        """Validates a password. First tries bcrypt, then falls back to SHA1 for legacy users."""
        # First, try the modern bcrypt hash
        if self.password_hash.startswith('$2b$'):  # Standard bcrypt prefix
            return check_password_hash(self.password_hash, password)
        # If it's not bcrypt, assume it's the legacy SHA1 from the PHP app
        else:
            # Hash the input password with SHA1 and compare
            sha1_hash = hashlib.sha1(password.encode()).hexdigest()
            return self.password_hash == sha1_hash

    # Class methods for querying
    @classmethod
    def find_by_username(cls, username):
        return cls.query.filter_by(username=username).first()

    @classmethod
    def find_by_id(cls, user_id):
        return cls.query.get(user_id)

    @classmethod
    def get_all_users(cls):
        return cls.query.all()

    @classmethod
    def username_exists(cls, username):
        return cls.query.filter_by(username=username).count() > 0

    def __repr__(self):
        return f'<User {self.username}>'
