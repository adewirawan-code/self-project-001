"""
Main views blueprint for the Raising Star application.
Handles authentication (login/logout) and main dashboard views.
""" 

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user, login_user, logout_user, login_required
from app.extensions import db
from app.models import User, MenuItem
from urllib.parse import urlparse, urljoin

# Create the main blueprint for views
bp = Blueprint('views', __name__)

@bp.app_context_processor
def inject_user_menu():
    """
    Injects the user-specific menu into the template context.
    This runs for every request, making 'user_menu' available in all templates.
    """
    if not current_user.is_authenticated:
        return {'user_menu': []}

    # 1. Fetch all active menu items, ordered for hierarchy
    all_menus = MenuItem.query.filter_by(is_active=True).order_by(MenuItem.parent_id, MenuItem.display_order).all()

    # 2. Filter items based on user permissions
    accessible_menu_ids = set()
    user_menu_items = []
    for item in all_menus:
        if item.permission_required is None or current_user.has_permission(item.permission_required):
            user_menu_items.append(item)
            accessible_menu_ids.add(item.menu_id)

    # 3. Build the hierarchical structure
    menu_tree = []
    menu_map = {item.menu_id: item for item in user_menu_items}

    for item in user_menu_items:
        item.children = [] # Add a children attribute
        if item.parent_id == 0:
            menu_tree.append(item)
        elif item.parent_id in menu_map:
            # Ensure parent is accessible before adding child
            menu_map[item.parent_id].children.append(item)

    return {'user_menu': menu_tree}


def is_safe_url(target):
    """
    Check if a target URL is safe to redirect to.
    
    Security measure to prevent open redirect vulnerabilities by ensuring
    the target URL belongs to the same host as the current application.
    
    Args:
        target (str): The target URL to validate
        
    Returns:
        bool: True if the URL is safe, False otherwise
    """
    if not target:
        return False
        
    # Parse the host URL of the current application
    ref_url = urlparse(request.host_url)
    
    # Parse the target URL, joining it with host URL for relative URLs
    test_url = urlparse(urljoin(request.host_url, target))
    
    # Check if the scheme is HTTP/HTTPS and the netloc (domain) matches
    return test_url.scheme in ('http', 'https') and \
           ref_url.netloc == test_url.netloc

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    """
    Main dashboard page after successful login.
    
    Requires authentication. Displays the main corporate dashboard with
    user-specific menu items based on their role permissions.
    """
    return render_template('main/corporate.html', title='Dashboard')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user authentication."""
    # If user is already logged in, redirect to main page
    if current_user.is_authenticated:
        print("✅ User already authenticated, redirecting to index")
        return redirect(url_for('views.index'))
    
    # Handle form submission
    if request.method == 'POST':
        username = request.form.get('txtUserName')
        password = request.form.get('txtPassword')
        
        print(f"🔐 Login attempt: username={username}, password={password}")
        
        # Validate input fields
        if not username or not password:
            flash('Please provide both username and password.', 'danger')
            return redirect(url_for('views.login'))
        
        # 1. Find the user in the database
        user = User.find_by_username(username)
        print(f"📋 User found: {user}")
        
        # 2. Check if user exists and password is correct
        if user is None:
            print("❌ User not found")
            flash('Invalid username or password. Please try again.', 'danger')
            return redirect(url_for('views.login'))
        
        print(f"🔑 Checking password for user: {user.username}")
        password_valid = user.check_password(password)
        print(f"✅ Password valid: {password_valid}")
        
        if not password_valid:
            print("❌ Invalid password")
            flash('Invalid username or password. Please try again.', 'danger')
            return redirect(url_for('views.login'))
        
        # 3. Check if user account is active
        if not user.is_active:
            print("❌ User account inactive")
            flash('Your account has been deactivated. Please contact an administrator.', 'danger')
            return redirect(url_for('views.login'))
        
        # 4. If all checks pass, log the user in
        print("✅ All checks passed, logging in user")
        login_user(user)
        
        # Update last login timestamp
        if hasattr(user, 'update_last_login'):
            user.update_last_login()
        db.session.commit()
        
        flash(f'Welcome back {user.username}! You are now logged in.', 'success')
        
        # 5. Handle 'next' parameter for redirecting after login
        next_page = request.args.get('next')
        print(f"➡️ Next page: {next_page}")
        
        # Security check: Ensure the next URL is safe to redirect to
        if not next_page or not is_safe_url(next_page):
            next_page = url_for('views.index')
            print(f"🔒 Using safe redirect to: {next_page}")
        
        print(f"🎯 Final redirect to: {next_page}")
        return redirect(next_page)
    
    # If it's a GET request, show the login form
    return render_template('login.html', title='Sign In')

@bp.route('/logout')
@login_required
def logout():
    """
    Handle user logout.
    
    Clears the user session and redirects to login page.
    Requires authentication to prevent CSRF attacks.
    """
    # Store username for flash message before logging out
    username = current_user.username
    
    # Log the user out (clears session)
    logout_user()
    
    flash(f'Goodbye {username}! You have been successfully logged out.', 'info')
    return redirect(url_for('views.login'))

# Add the update_last_login method to the User model if it doesn't exist
# This should be added to app/models/user.py, but we'll handle it here temporarily
def add_update_last_login_method():
    """
    Dynamically add update_last_login method to User model if it doesn't exist.
    This is a temporary workaround - ideally this method should be in the User model.
    """
    if not hasattr(User, 'update_last_login'):
        def update_last_login(self):
            """Update the last login timestamp for the user."""
            from datetime import datetime
            self.last_login = datetime.utcnow()
        
        User.update_last_login = update_last_login

# Call the function to add the method when this module is imported
add_update_last_login_method()