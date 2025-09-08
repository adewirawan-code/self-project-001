#!/usr/bin/env python3
"""
Reset passwords using PyMySQL connection.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def reset_passwords_pymysql():
    try:
        # First test direct PyMySQL connection
        import pymysql
        from pymysql import Error
        
        print("Testing direct PyMySQL connection...")
        
        connection = pymysql.connect(
            host='localhost',
            user='ucode',
            password='Password.1',
            database='code321',
            charset='utf8mb4'
        )
        
        print("✅ Direct PyMySQL connection successful!")
        
        # Now use Flask app to reset passwords
        from app import create_app
        from app.extensions import db
        from app.models import User
        
        app = create_app()
        
        with app.app_context():
            users = User.query.all()
            
            for user in users:
                print(f"Resetting password for: {user.username}")
                
                if user.username == 'superadmin':
                    user.set_password('superadmin123')
                elif user.username == 'admin':
                    user.set_password('admin123')
                elif user.username == 'ade':
                    user.set_password('ade123')
                else:
                    user.set_password('password123')
                
                db.session.add(user)
            
            db.session.commit()
            print("✅ All passwords reset using PyMySQL!")
            print("Login credentials:")
            print("- superadmin / superadmin123")
            print("- admin / admin123") 
            print("- ade / ade123")
            
        connection.close()
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    reset_passwords_pymysql()
