"""
Extensions module for the Raising Star application.
This module initializes all Flask extensions to avoid circular imports.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Initialize extensions
db = SQLAlchemy()
login = LoginManager()

# Export extensions
__all__ = ['db', 'login']