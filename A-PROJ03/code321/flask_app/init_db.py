"""
Database initialization script for the Raising Star application.
"""

import os
import sys
import time
from datetime import datetime

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def initialize_database():
    """Initialize the database with all tables and default data."""
    try:
        from app import create_app
        from app.extensions import db
        from app.models import Role, Permission, MenuItem
        
        print(f"[{datetime.now()}] Starting database initialization...")
        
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
            
            roles_created = 0
            for role_name, description, is_default in default_roles:
                if not Role.query.filter_by(role_name=role_name).first():
                    role = Role(role_name=role_name, role_description=description, is_default=is_default)
                    db.session.add(role)
                    roles_created += 1
                    print(f"✅ Added role: {role_name}")
            
            db.session.commit()
            print(f"✅ {roles_created} default roles created successfully!")
            
            # Add a default super admin user if none exists
            from app.models import User
            if not User.query.filter_by(username='admin').first():
                admin_user = User(
                    username='admin',
                    email='admin@raisingstar.com',
                    first_name='System',
                    last_name='Administrator',
                    roleid=1  # Super Administrator
                )
                admin_user.set_password('admin123')
                db.session.add(admin_user)
                db.session.commit()
                print("✅ Default admin user created: admin / admin123")
            
            print(f"[{datetime.now()}] Database initialization completed successfully!")
            
    except Exception as e:
        print(f"❌ Error during database initialization: {e}")
        print("Troubleshooting tips:")
        print("1. Make sure MySQL server is running: sudo systemctl start mysql")
        print("2. Check if the database 'code321' exists")
        print("3. Verify MySQL user credentials in .env file")
        print("4. If using MySQL 8+, try: ALTER USER 'ucode'@'localhost' IDENTIFIED WITH mysql_native_password BY 'ucode555';")
        sys.exit(1)

def check_mysql_connection():
    """Check if MySQL connection is working."""
    try:
        import mysql.connector
        from config import Config
        
        # Extract connection details from config
        # This is a simple way to parse the connection string
        connection_string = Config.SQLALCHEMY_DATABASE_URI
        if 'mysql+pymysql://' in connection_string:
            parts = connection_string.replace('mysql+pymsql://', '').split('@')
            user_pass = parts[0].split(':')
            host_db = parts[1].split('/')
            
            conn = mysql.connector.connect(
                host=host_db[0],
                user=user_pass[0],
                password=user_pass[1],
                database=host_db[1]
            )
            conn.close()
            print("✅ MySQL connection test successful!")
            return True
            
    except Exception as e:
        print(f"❌ MySQL connection test failed: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("Raising Star - Database Initialization")
    print("=" * 60)
    
    # Optional: Test connection first
    if check_mysql_connection():
        initialize_database()
    else:
        print("Please fix MySQL connection issues first.")
        sys.exit(1)
