#!/usr/bin/env python3
"""
Fix user passwords to use bcrypt hashing.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def fix_passwords():
    try:
        from app import create_app
        from app.extensions import db
        from app.models import User
        import hashlib
        
        app = create_app()
        
        with app.app_context():
            users = User.query.all()
            
            for user in users:
                print(f"Checking user: {user.username}")
                print(f"Current hash: {user.password_hash}")
                
                # If it's a SHA1 hash (not starting with $2b$), update to bcrypt
                if user.password_hash and not user.password_hash.startswith('$2b$'):
                    print(f"Updating {user.username} from SHA1 to bcrypt...")
                    
                    # For these specific users, we know the passwords
                    if user.username == 'superadmin':
                        user.set_password('superadmin123')
                    elif user.username == 'ade':
                        user.set_password('ade123')
                    elif user.username == 'testadmin':
                        user.set_password('admin123')
                    else:
                        user.set_password('password123')
                    
                    db.session.add(user)
                    print(f"Updated {user.username}")
                
                print("-" * 40)
            
            db.session.commit()
            print("✅ All passwords updated to bcrypt!")
            
    except Exception as e:
        print(f"❌ Error fixing passwords: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    fix_passwords()
