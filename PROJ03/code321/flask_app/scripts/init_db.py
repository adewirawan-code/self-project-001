#!/usr/bin/env python3
"""
Environment-agnostic database initialization script.
Works across all VirtualBox instances and GitLab repositories.
"""

import os
import sys
import argparse

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def initialize_database(force=False):
    """Initialize database with consistent data across all environments."""
    try:
        from app import create_app
        from app.extensions import db
        from app.models import Role, User, MenuItem, Permission, RolePermission
        
        print("🚀 Initializing database for cross-environment compatibility...")
        print("=" * 60)
        
        app = create_app()
        
        with app.app_context():
            if force:
                print("⚠️  Force mode: Dropping and recreating all tables...")
                db.drop_all()
            
            # Create all tables
            db.create_all()
            print("✅ Database tables created/verified")
            
            # Create default roles (idempotent)
            default_roles = create_default_roles()
            
            # Create default admin users (idempotent)
            create_default_users(default_roles)
            
            # Create menu items (idempotent)
            create_menu_items()

            # Create default permissions and assign them
            assign_default_permissions(default_roles)
            
            print("=" * 60)
            print("🎉 Database initialized successfully!")
            print("Default admin credentials:")
            print("- superadmin / superadmin123")
            print("- admin / admin123")
            print("- ade / ade123")
            
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def create_default_roles():
    """Create default roles consistently across environments."""
    from app.models import Role
    from app.extensions import db

    default_roles = [
        ('Super Administrator', 'Has full access to all system features', False),
        ('Administrator', 'Can manage users and content', False),
        ('Moderator', 'Can moderate content and manage basic user functions', False),
        ('User', 'Regular user with basic access', True),
        ('Application User', 'Can access specific application features like profile and reporting', False)
    ]
    
    roles_dict = {}
    for name, description, is_default in default_roles:
        role = Role.query.filter_by(role_name=name).first()
        if not role:
            role = Role(role_name=name, role_description=description, is_default=is_default)
            db.session.add(role)
            print(f"✅ Created role: {name}")
        else:
            print(f"ℹ️  Role exists: {name}")
        roles_dict[name] = role
    
    db.session.commit()
    return roles_dict

def create_default_users(roles_dict):
    """Create default users with consistent password hashing."""
    from app.models import User
    from app.extensions import db
    
    default_users = [
        ('superadmin', 'superadmin123', 'superadmin@raisingstar.com', 'Super', 'Admin', 'Super Administrator'),
        ('admin', 'admin123', 'admin@raisingstar.com', 'System', 'Administrator', 'Super Administrator'),
        ('ade', 'ade123', 'ade@raisingstar.com', 'Ade', 'User', 'Super Administrator')
    ]
    
    for username, password, email, first_name, last_name, role_name in default_users:
        user = User.query.filter_by(username=username).first()
        if not user:
            # Use our consistent creation method
            user = User.create_consistent_user(
                username=username,
                password=password,
                email=email,
                role_id=roles_dict[role_name].role_id,
                first_name=first_name,
                last_name=last_name,
                is_active=True
            )
            db.session.add(user)
            print(f"✅ Created user: {username}")
        else:
            # Ensure password is using bcrypt
            if not user.password_hash.startswith('$2b$'):
                user.set_password(password, force_bcrypt=True)
                db.session.add(user)
                print(f"🔄 Updated password hash for: {username}")
            else:
                print(f"ℹ️  User exists: {username}")
    
    db.session.commit()

def create_menu_items():
    """Create consistent menu items across environments."""
    from app.models import MenuItem
    from app.extensions import db

    """ Menu structure is not shown in the UI, but kept for reference:
    menu_data = [
        # Format: (menu_id, menu_name, menu_url, menu_icon, parent_id, display_order, permission_required)
        (1, 'Dashboard', '/', 'fas fa-home', 0, 1, None),
        (2, 'User Management', '#', 'fas fa-users', 0, 2, 'user_read'), # parent_id 2
        (3, 'All Users', '/admin/users', 'fas fa-list', 2, 1, 'user_read'),
        (4, 'Add User', '/admin/users/add', 'fas fa-plus', 2, 2, 'user_create'),
        (5, 'Roles & Permissions', '/admin/roles', 'fas fa-shield-alt', 2, 3, 'user_manage_roles'),
        (6, 'Application', '#', 'fas fa-window-restore', 0, 3, 'access_application_menu'), # parent_id 6
        (7, 'User Profile', '/app/profile', 'fas fa-user-circle', 6, 1, 'view_user_profile'),
        (8, 'Reporting', '/app/reports', 'fas fa-chart-pie', 6, 2, 'view_application_reports'),
        (9, 'Content', '#', 'fas fa-file', 0, 4, 'content_read'),
        (10, 'Reports', '#', 'fas fa-chart-bar', 0, 5, 'view_reports'),
        (11, 'System', '#', 'fas fa-cog', 0, 6, 'system_settings')
    ]
    """
    menu_data = [
        # Format: (menu_id, menu_name, menu_url (endpoint), menu_icon, parent_id, display_order, permission_required)
        (1, 'Dashboard', 'views.index', 'fas fa-home', 0, 1, None),
        (2, 'User Management', '#', 'fas fa-users', 0, 2, 'user_read'),
        (3, 'All Users', 'admin.user_management', 'fas fa-list', 2, 1, 'user_read'),
        (4, 'Add User', 'admin.add_user', 'fas fa-plus', 2, 2, 'user_create'),
        (5, 'Roles & Permissions', 'admin.manage_roles', 'fas fa-shield-alt', 2, 3, 'user_manage_roles'),
        (6, 'Application', '#', 'fas fa-window-restore', 0, 3, 'access_application_menu'),
        (7, 'User Profile', 'application.user_profile', 'fas fa-user-circle', 6, 1, 'view_user_profile'),
        (8, 'Reporting', 'application.reporting', 'fas fa-chart-pie', 6, 2, 'view_application_reports'),
        (9, 'Content', '#', 'fas fa-file', 0, 4, 'content_read'),
        (10, 'Reports', '#', 'fas fa-chart-bar', 0, 5, 'view_reports'),
        (11, 'System', '#', 'fas fa-cog', 0, 6, 'system_settings')
    ]
    for menu_id, menu_name, menu_url, menu_icon, parent_id, display_order, permission_required in menu_data:
        menu = MenuItem.query.filter_by(menu_id=menu_id).first()
        if not menu:
            menu = MenuItem(
                menu_id=menu_id,
                menu_name=menu_name,
                menu_url=menu_url,
                menu_icon=menu_icon,
                parent_id=parent_id,
                display_order=display_order,
                permission_required=permission_required,
                is_active=True
            )
            db.session.add(menu)
            print(f"✅ Created menu: {menu_name}")
        else:
            print(f"ℹ️  Menu exists: {menu_name}")
    
    db.session.commit()

def assign_default_permissions(roles_dict):
    """Create and assign default permissions to roles."""
    from app.models import Permission, RolePermission
    from app.extensions import db

    permissions_data = [
        ('user_create', 'Create new users', 'User Management'),
        ('user_read', 'View users', 'User Management'),
        ('user_update', 'Edit users', 'User Management'),
        ('user_delete', 'Delete users', 'User Management'),
        ('user_manage_roles', 'Manage user roles', 'User Management'),
        ('content_read', 'Read content', 'Content Management'),
        ('content_create', 'Create content', 'Content Management'),
        ('content_edit', 'Edit content', 'Content Management'),
        ('content_delete', 'Delete content', 'Content Management'),
        ('system_settings', 'Manage system settings', 'System'),
        ('view_reports', 'View system reports', 'Reports'),
        ('access_application_menu', 'Can see the Application menu', 'Application'),
        ('view_user_profile', 'Can view their own user profile page', 'Application'),
        ('view_application_reports', 'Can view the application-specific reporting page', 'Application')
    ]

    permissions_dict = {}
    for name, desc, category in permissions_data:
        perm = Permission.query.filter_by(permission_name=name).first()
        if not perm:
            perm = Permission(permission_name=name, permission_description=desc, category=category)
            db.session.add(perm)
            print(f"✅ Created permission: {name}")
        else:
            print(f"ℹ️  Permission exists: {name}")
        permissions_dict[name] = perm
    db.session.commit()

    # --- Assign permissions to roles ---
    # Super Admin gets all permissions
    super_admin_role = roles_dict['Super Administrator']
    super_admin_role.permissions = list(permissions_dict.values())
    print(f"✅ Assigned all permissions to '{super_admin_role.role_name}'")

    # Application User gets specific permissions
    app_user_role = roles_dict.get('Application User')
    if app_user_role:
        app_user_permissions_to_add = [
            permissions_dict['access_application_menu'],
            permissions_dict['view_user_profile'],
            permissions_dict['view_application_reports']
        ]
        # Use a set to avoid duplicates if re-running
        current_perms = set(app_user_role.permissions)
        for p_to_add in app_user_permissions_to_add:
            current_perms.add(p_to_add)
        app_user_role.permissions = list(current_perms)
        print(f"✅ Assigned application permissions to '{app_user_role.role_name}'")

    db.session.commit()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Initialize database for cross-environment compatibility')
    parser.add_argument('--force', action='store_true', help='Force recreate all tables (WARNING: Deletes all data)')
    args = parser.parse_args()
    
    initialize_database(force=args.force)