#!/usr/bin/env python3
"""
Minimal script to create database tables without importing views
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Create a minimal app just for database operations
app = Flask(__name__)
app.config.from_object(Config)

# Initialize SQLAlchemy
db = SQLAlchemy(app)

# Define models directly here to avoid import issues
class User(db.Model):
    __tablename__ = 'tUser'
    userid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    roleid = db.Column(db.Integer, nullable=False)
    isLogin = db.Column(db.Boolean, default=False)

class Menu(db.Model):
    __tablename__ = 'menus'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    controller = db.Column(db.String(64))
    parent_id = db.Column(db.Integer, default=0)
    is_show = db.Column(db.Boolean, default=True)
    lock = db.Column(db.Integer)

# Create tables
with app.app_context():
    db.create_all()
    # print("All database tables created successfully!") -- remove because updating with script and samples below
    # print("Available tables:", db.engine.table_names()) -- remove because causing error
    # For newer versions of SQLAlchemy
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    table_names = inspector.get_table_names()
    print("Available tables:", table_names)

    # Add sample menu data
    try:
        # Clear existing data
        db.session.query(Menu).delete()
        
        # Add main menus
        main_menus = [
            Menu(name='Home', controller='', parent_id=0, is_show=True),
            Menu(name='System Administration', controller='sysadmin', parent_id=0, is_show=True),
            Menu(name='Reports', controller='reports', parent_id=0, is_show=True)
        ]
        
        for menu in main_menus:
            db.session.add(menu)
        
        db.session.commit()
        print("Sample menu data added successfully!")
        
    except Exception as e:
        print(f"Error adding menu data: {e}")
        db.session.rollback()
