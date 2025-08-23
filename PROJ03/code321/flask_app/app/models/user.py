from app.extensions import db  # Changed import
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import hashlib
from datetime import datetime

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

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        if self.password_hash.startswith('$2b$'):
            return check_password_hash(self.password_hash, password)
        else:
            sha1_hash = hashlib.sha1(password.encode()).hexdigest()
            return self.password_hash == sha1_hash

    def has_permission(self, permission_name):
        """Check if user has a specific permission"""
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
        
        return accessible_menus

    @classmethod
    def find_by_username(cls, username):
        return cls.query.filter_by(username=username, is_active=True).first()

    @classmethod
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
