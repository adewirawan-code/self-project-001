#!/usr/bin/env python3
"""
Debug script to check password hashing and verification.
"""

import os
import sys
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def debug_password():
    print("🔍 Debugging password authentication...")
    print("=" * 50)
    
    # Test the SHA1 hash that MySQL created
    password = 'superadmin123'
    sha1_hash = hashlib.sha1(password.encode()).hexdigest()
    
    print(f"Password: {password}")
    print(f"SHA1 Hash: {sha1_hash}")
    print("=" * 50)
    
    # Check what's stored in the database
    try:
        from app import create_app
        from app.extensions import db
        from app.models import User
        
        app = create_app()
        
        with app.app_context():
            users = User.query.all()
            
            print("Users in database:")
            print("-" * 50)
            for user in users:
                print(f"Username: {user.username}")
                print(f"Password Hash: {user.password_hash}")
                print(f"Hash Length: {len(user.password_hash) if user.password_hash else 0}")
                print(f"Hash Type: {'SHA1' if user.password_hash and not user.password_hash.startswith('$2b$') else 'Bcrypt'}")
                print("-" * 30)
                
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    debug_password()