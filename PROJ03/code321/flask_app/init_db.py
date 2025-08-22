from app import create_app, db
from app.models import User

def init_database():
    """Initialize the database and create tables"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Optional: Create a test user
        try:
            test_user = User(
                username='testadmin',
                email='admin@example.com',
                roleid=1,
                isLogin=False
            )
            test_user.set_password('securepassword123')
            db.session.add(test_user)
            db.session.commit()
            print("Test user 'testadmin' created successfully!")
        except Exception as e:
            print(f"Error creating test user: {e}")
            db.session.rollback()

   	# Optional: Create some sample menu items
        try:
            # Main menus (parent_id = 0)
            main_menu1 = Menu(name='Home', controller='', parent_id=0, is_show=True)
            main_menu2 = Menu(name='System Admin', controller='sysadmin', parent_id=0, is_show=True)
            
            # Sub-menus (parent_id would point to main menu IDs)
            # Note: We need to add these after the main menus are committed to get their IDs
            
            db.session.add(main_menu1)
            db.session.add(main_menu2)
            db.session.commit()
            print("Sample menu items created successfully!")
        except Exception as e:
            print(f"Error creating menu items: {e}")
            db.session.rollback()

if __name__ == '__main__':
    init_database()
