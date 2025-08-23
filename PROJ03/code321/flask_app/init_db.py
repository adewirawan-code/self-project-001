"""
Database initialization script for the Raising Star application.
"""

import os
import sys

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def initialize_database():
    """Initialize the database with all tables and default data."""
    from app import create_app
    from app.extensions import db
    from app.models import Role, Permission, MenuItem
    
    # Create application instance
    app = create_app()
    
    with app.app_context():
        print("Creating database tables...")
        
        # Create all tables
        db.create_all()
        print("✅ Database tables created successfully!")
        
        # Add default roles
        default_roles = [
            ('Super Administrator', 'Has full access to all system features', False),
            ('Administrator', 'Can manage users and content', False),
            ('Moderator', 'Can moderate content and manage basic user functions', False),
            ('User', 'Regular user with basic access', True)
        ]
        
        for role_name, description, is_default in default_roles:
            if not Role.query.filter_by(role_name=role_name).first():
                role = Role(role_name=role_name, role_description=description, is_default=is_default)
                db.session.add(role)
                print(f"✅ Added role: {role_name}")
        
        db.session.commit()
        print("✅ Default roles created successfully!")

if __name__ == '__main__':
    initialize_database()