#!/usr/bin/env python3
"""
Test script to check if models can be imported
"""

try:
    from PROJ03.code321.flask_app.app.models.user_2 import User
    print("✓ User model imported successfully")
except ImportError as e:
    print(f"✗ Error importing User: {e}")

try:
    from app.models.menu import Menu
    print("✓ Menu model imported successfully")
except ImportError as e:
    print(f"✗ Error importing Menu: {e}")

try:
    from app.models import User, Menu
    print("✓ Both models imported from app.models successfully")
except ImportError as e:
    print(f"✗ Error importing from app.models: {e}")
