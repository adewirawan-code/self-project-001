#!/usr/bin/env python3
"""
Create a new admin user.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_new_admin():
    try:
        from app import create_app
        from app.extensions import db
        from app.models import User, Role
        
        app = create_app()
        
        with app.app_context():
            # Find Super Administrator role
            admin_role = Role.query.filter_by(role_name='Super Administrator').first()
            
            if not admin_role:
                print("❌ Super Administrator role not found.")
                return
            
            # Create new admin user
            new_admin = User(
                username='superadmin',
                email='superadmin@raisingstar.com',
                first_name='Super',
                last_name='Admin',
                roleid=admin_role.role_id,
                is_active=True
            )
            new_admin.set_password('superadmin123')
            
            db.session.add(new_admin)
            db.session.commit()
            
            print("✅ New admin user created!")
            print(f"Username: superadmin")
            print(f"Password: superadmin123")
            print(f"Email: superadmin@raisingstar.com")
            print(f"Role: Super Administrator")
            
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")

if __name__ == '__main__':
    create_new_admin()
