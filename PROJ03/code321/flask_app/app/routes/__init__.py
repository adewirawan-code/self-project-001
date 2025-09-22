"""
Routes package initializer.
This file imports all the blueprints from the routes module and exposes them
so they can be easily registered in the application factory.
"""
from .admin import admin_bp
from .application import application_bp

__all__ = ['admin_bp', 'application_bp']