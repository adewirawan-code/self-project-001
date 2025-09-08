#!/usr/bin/env python3
"""
Upgrade specific user's password from SHA1 to bcrypt.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def upgrade_user_password(username, password):
    """Upgrade a user's password from SHA1 to bcrypt."""
    try:
        from app import create_app
        from app.extensions import db
        from app.models import User
        
        app = create_app()
        
        with app.app_context():
            user = User.query.filter_by(username=username).first()
            if not user:
                print(f"❌ User '{username}' not found")
                return False
            
            print(f"Found user: {user.username}")
            print(f"Current hash: {user.password_hash}")
            
            if user.upgrade_password_hash(password):
                print(f"✅ Upgraded password for user: {username}")
                print(f"New hash: {user.password_hash}")
                return True
            else:
                print(f"ℹ️  Password already uses bcrypt or upgrade not needed")
                return False
                
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python upgrade_password.py <username> <password>")
        sys.exit(1)
    
    username = sys.argv[1]
    password = sys.argv[2]
    
    upgrade_user_password(username, password)