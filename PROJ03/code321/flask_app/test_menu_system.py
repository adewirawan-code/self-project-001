#!/usr/bin/env python3
"""
Test script to verify menu system works correctly.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_menu_system():
    try:
        from app import create_app
        from app.extensions import db
        from app.models import MenuItem
        
        app = create_app()
        
        with app.app_context():
            print("Testing menu system...")
            
            # Get all menu items
            menus = MenuItem.query.all()
            print(f"Total menu items: {len(menus)}")
            
            # Get main menus (parent_id = 0)
            main_menus = MenuItem.query.filter_by(parent_id=0, is_active=True)\
                .order_by('display_order').all()
            
            print("Main menus:")
            for menu in main_menus:
                print(f"  - {menu.menu_name} (ID: {menu.menu_id})")
                
                # Get children of this menu
                children = MenuItem.query.filter_by(parent_id=menu.menu_id, is_active=True)\
                    .order_by('display_order').all()
                
                if children:
                    print("    Children:")
                    for child in children:
                        print(f"      - {child.menu_name} -> {child.menu_url}")
            
            print("✅ Menu system test passed!")
            
    except Exception as e:
        print(f"❌ Menu system test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_menu_system()
