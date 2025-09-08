#!/usr/bin/env python3
"""
Initialize database using PyMySQL as an alternative.
"""

import os
import sys

# Use PyMySQL instead of mysql-connector
os.environ['DATABASE_URL'] = 'mysql+pymysql://ucode:ucode555@localhost/code321'

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import create_app
    from app.extensions import db
    from app.models import Role, User
    
    print("Initializing with PyMySQL...")
    app = create_app()
    
    with app.app_context():
        db.create_all()
        print("✅ Tables created with PyMySQL!")
        
        # Create default roles and admin user
        # ... (same as previous script)
        
except Exception as e:
    print(f"❌ PyMySQL also failed: {e}")
    print("Please check your MySQL installation and user permissions.")
