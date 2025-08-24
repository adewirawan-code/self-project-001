from app.extensions import db  # Changed import

class Role(db.Model):
    __tablename__ = 'roles'
    
    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(50), unique=True, nullable=False)
    role_description = db.Column(db.Text)
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    # Relationship
    users = db.relationship('User', backref='role_details', lazy='dynamic')
    permissions = db.relationship('Permission', secondary='role_permissions', backref='roles')
    
    def __repr__(self):
        return f'<Role {self.role_name}>'

class Permission(db.Model):
    __tablename__ = 'permissions'
    
    permission_id = db.Column(db.Integer, primary_key=True)
    permission_name = db.Column(db.String(100), unique=True, nullable=False)
    permission_description = db.Column(db.Text)
    category = db.Column(db.String(50))
    
    def __repr__(self):
        return f'<Permission {self.permission_name}>'

class RolePermission(db.Model):
    __tablename__ = 'role_permissions'
    
    role_id = db.Column(db.Integer, db.ForeignKey('roles.role_id'), primary_key=True)
    permission_id = db.Column(db.Integer, db.ForeignKey('permissions.permission_id'), primary_key=True)

class MenuItem(db.Model):
    __tablename__ = 'menu_items'
    
    menu_id = db.Column(db.Integer, primary_key=True)
    menu_name = db.Column(db.String(100), nullable=False)
    menu_url = db.Column(db.String(200))
    menu_icon = db.Column(db.String(50))
    parent_id = db.Column(db.Integer, db.ForeignKey('menu_items.menu_id'), default=0)
    display_order = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    permission_required = db.Column(db.String(100))
    
    # Self-referential relationship for parent-child menu items
    children = db.relationship('MenuItem', backref=db.backref('parent', remote_side=[menu_id]), lazy='dynamic')
    
    def __repr__(self):
        return f'<MenuItem {self.menu_name}>'
