from app.extensions import db  # Changed import
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import hashlib
import os
import logging
#from flask_app.logging_config import AuditLogger
from datetime import datetime


# Use the same instance as initialized in your app
# audit_logger = AuditLogger(enabled=True, log_level='DEBUG', log_folder='/tmp/audit_trail.log', max_mb=10)  
logger = logging.getLogger("user.auth")
logger.setLevel(logging.DEBUG)
class User(UserMixin, db.Model): 
    __tablename__ = 'tUser'

    userid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    roleid = db.Column(db.Integer, db.ForeignKey('roles.role_id'), nullable=False)
    isLogin = db.Column(db.Boolean, default=False)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)
    last_login = db.Column(db.TIMESTAMP)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    updated_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp(), 
                          onupdate=db.func.current_timestamp())

    def get_id(self):
        return self.userid
    
    def update_last_login(self):
        """Update the last login timestamp for the user."""
        from datetime import datetime
        self.last_login = datetime.utcnow()

    # Password Setting with Consistent Hashing 25/08/2025
    def set_password(self, password, force_bcrypt=True): 
        """
        Set password with consistent hashing method across all environments.
        """
        if force_bcrypt:
            # Always use bcrypt for new systems
            self.password_hash = generate_password_hash(password)
        else:
            # For migration compatibility, use SHA1 if specified
            self.password_hash = hashlib.sha1(password.encode()).hexdigest()

    # Password Verification with Automatic Migration 25/08/2025      
    def check_password(self, password):
        #audit_logger.log('info', f"User '{self.username}' attempted login.")
        """
        Check password against stored hash.
        Allow Werkzeug's supported hashes (pbkdf2, bcrypt).
        Deny SHA1 hashes for security.
        """
        logger.debug(f"check_password called for username: {self.username}")
        logger.debug(f"Plain password: {password}")
        logger.debug(f"Stored password_hash: {self.password_hash}")

        if not self.password_hash:
            #audit_logger.log('warning', f"User '{self.username}' has no password hash set.")
            return False

        if self.password_hash.startswith(('pbkdf2:', '$2b$', '$2a$', '$2y$')):
            result = check_password_hash(self.password_hash, password)
            #audit_logger.log('debug', f"Password check for '{self.username}': {result}")
            return result
        else:
            #audit_logger.log('warning', f"User '{self.username}' has unsupported hash format.")
            return False

    def upgrade_password_hash(self, password):
        """
        Manually upgrade SHA1 hash to bcrypt.
        Call this method when you want to upgrade a user's password.
        """
        if self.password_hash and not self.password_hash.startswith('$2b$'):
            from app.extensions import db
            self.set_password(password)  # This uses bcrypt
            db.session.commit()
            return True
        return False

    # Permission and Menu Handling
    def has_permission(self, permission_name):
        """Check if user has a specific permission"""
        logger.debug(f"Checking permission '{permission_name}' for user '{self.username}'") # Debug log
        from app.models.role import RolePermission, Permission
        return db.session.query(RolePermission).join(Permission).filter(
            RolePermission.role_id == self.roleid,
            Permission.permission_name == permission_name  
        ).count() > 0

    def get_accessible_menu(self):
        """Get menu items accessible to the user based on permissions"""
        from app.models.role import MenuItem
        # Get all menu items that don't require permission or where user has the required permission
        accessible_menus = []
        main_menus = MenuItem.query.filter_by(parent_id=0, is_active=True).order_by('display_order').all()
            
        for menu in main_menus:
            if not menu.permission_required or self.has_permission(menu.permission_required):
                # Get accessible children for this menu
                children = MenuItem.query.filter_by(parent_id=menu.menu_id, is_active=True).order_by('display_order').all()
                accessible_children = [child for child in children if not child.permission_required or self.has_permission(child.permission_required)]
                menu_dict = {
                    'menu_id': menu.menu_id,
                    'menu_name': menu.menu_name,
                    'menu_url': menu.menu_url,
                    'menu_icon': menu.menu_icon,
                    'children': accessible_children
                }
                accessible_menus.append(menu_dict)
                logger.debug(f"Added menu '{menu.menu_name}' for user '{self.username}'") # Debug log
        return accessible_menus

    @classmethod # Query Methods
    def find_by_username(cls, username):
        return cls.query.filter_by(username=username, is_active=True).first()

    @classmethod # Query Methods
    def find_by_id(cls, user_id):
        return cls.query.get(user_id)

    @classmethod
    def get_all_users(cls):
        return cls.query.filter_by(is_active=True).all()

    @classmethod
    def username_exists(cls, username):
        return cls.query.filter_by(username=username).count() > 0

    def __repr__(self):
        return f'<User {self.username}>'
