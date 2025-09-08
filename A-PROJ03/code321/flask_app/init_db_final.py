#!/usr/bin/env python3
"""
Final database initialization script with proper error handling.
"""

import os
import sys
import importlib

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """Check if all required dependencies are installed."""
    required_packages = ['cryptography', 'mysql.connector', 'flask', 'flask_sqlalchemy']
    
    print("Checking dependencies...")
    for package in required_packages:
        try:
            importlib.import_module(package.split('.')[0])
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - Please install: pip install {package}")
            return False
    return True

def setup_database():
    """Main database setup function."""
    print("=" * 60)
    print("Raising Star - Database Initialization")
    print("=" * 60)
    
    if not check_dependencies():
        print("Please install missing dependencies first.")
        return
    
    # Set the database connection string
    os.environ['DATABASE_URL'] = 'mysql+mysqlconnector://ucode:Password.1@localhost/code321'
    
    try:
        from app import create_app
        from app.extensions import db
        from app.models import Role, User
        
        print("Creating application instance...")
        app = create_app()
        
        print("Initializing database...")
        with app.app_context():
            # Create all tables
            db.create_all()
            print("✅ Database tables created successfully!")
            
            # Create default roles
            create_default_roles()
            
            # Create default admin user
            create_default_admin()
            
            print("=" * 60)
            print("🎉 Database initialization completed successfully!")
            print("You can now start the application with: python run.py")
            print("Default admin credentials: admin / admin123")
            
    except Exception as e:
        print(f"❌ Error during initialization: {e}")
        print("\nTroubleshooting steps:")
        print("1. Make sure MySQL server is running: sudo systemctl start mysql")
        print("2. Verify database exists: mysql -u root -p -e 'SHOW DATABASES'")
        print("3. Check user permissions: mysql -u root -p -e \"SHOW GRANTS FOR 'ucode'@'localhost'\"")
        print("4. Try alternative driver: pip install pymysql")
        import traceback
        traceback.print_exc()

def create_default_roles():
    """Create default roles in the database."""
    from app.models import Role
    
    default_roles = [
        ('Super Administrator', 'Has full access to all system features', False),
        ('Administrator', 'Can manage users and content', False),
        ('Moderator', 'Can moderate content and manage basic user functions', False),
        ('User', 'Regular user with basic access', True)
    ]
    
    roles_created = 0
    for name, description, is_default in default_roles:
        if not Role.query.filter_by(role_name=name).first():
            role = Role(role_name=name, role_description=description, is_default=is_default)
            db.session.add(role)
            roles_created += 1
            print(f"✅ Created role: {name}")
    
    db.session.commit()
    print(f"✅ Created {roles_created} default roles")

def create_default_admin():
    """Create default admin user."""
    from app.models import User, Role
    
    # Find or create Super Administrator role
    admin_role = Role.query.filter_by(role_name='Super Administrator').first()
    
    if not admin_role:
        print("❌ Super Administrator role not found - creating it...")
        admin_role = Role(role_name='Super Administrator', role_description='Full access', is_default=False)
        db.session.add(admin_role)
        db.session.commit()
    
    # Create admin user if it doesn't exist
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            email='admin@raisingstar.com',
            first_name='System',
            last_name='Administrator',
            roleid=admin_role.role_id,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Created default admin user: admin / admin123")
    else:
        print("ℹ️  Admin user already exists")

if __name__ == '__main__':
    setup_database()
