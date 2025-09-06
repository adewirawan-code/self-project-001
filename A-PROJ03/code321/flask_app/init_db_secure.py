#!/usr/bin/env python3
"""
Database initialization with secure authentication handling.
"""

import os
import sys
import mysql.connector
from mysql.connector import errorcode

def setup_database():
    print("🔧 Setting up database with secure authentication...")
    
    # Test connection with different methods
    if test_mysql_connection():
        initialize_database()
    else:
        print("❌ Please check your MySQL configuration.")
        print("Try these solutions:")
        print("1. pip install cryptography")
        print("2. Or run: pip install pymysql cryptography")
        print("3. Update .env to use: mysql+pymysql://ucode:ucode555@localhost/code321")

def test_mysql_connection():
    """Test MySQL connection with different authentication methods."""
    methods = [
        {'auth_plugin': 'caching_sha2_password', 'name': 'caching_sha2_password'},
        {'auth_plugin': 'mysql_native_password', 'name': 'mysql_native_password'},
        {'auth_plugin': '', 'name': 'default'}
    ]
    
    for method in methods:
        try:
            conn = mysql.connector.connect(
                host='localhost',
                user='ucode',
                password='Password.1',
                database='code321',
                auth_plugin=method['auth_plugin']
            )
            print(f"✅ Success with {method['name']} authentication!")
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Failed with {method['name']}: {e}")
    
    return False

def initialize_database():
    """Initialize the database schema."""
    try:
        # Use pymysql to avoid authentication issues
        os.environ['DATABASE_URL'] = 'mysql+pymysql://ucode:ucode555@localhost/code321'
        
        from app import create_app
        from app.extensions import db
        from app.models import Role, User
        
        app = create_app()
        
        with app.app_context():
            print("Creating tables...")
            db.create_all()
            
            # Create default roles
            roles = [
                ('Super Administrator', 'Full access', False),
                ('Administrator', 'Manage users/content', False),
                ('Moderator', 'Basic moderation', False),
                ('User', 'Basic access', True)
            ]
            
            for name, desc, is_default in roles:
                if not Role.query.filter_by(role_name=name).first():
                    role = Role(role_name=name, role_description=desc, is_default=is_default)
                    db.session.add(role)
            
            db.session.commit()
            print("✅ Default roles created!")
            
            # Create admin user
            if not User.query.filter_by(username='admin').first():
                admin_role = Role.query.filter_by(role_name='Super Administrator').first()
                admin = User(
                    username='admin',
                    email='admin@example.com',
                    first_name='System',
                    last_name='Admin',
                    roleid=admin_role.role_id
                )
                admin.set_password('admin123')
                db.session.add(admin)
                db.session.commit()
                print("✅ Admin user created: admin/admin123")
            
            print("🎉 Database setup complete!")
            
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    setup_database()
