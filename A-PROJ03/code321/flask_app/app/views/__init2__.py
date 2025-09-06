from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user, login_user, logout_user, login_required
from app.extensions import db  # Changed import
from app.models import User, MenuItem
#from werkzeug.urls import url_parse compatibility issue
from urllib.parse import urlparse, urljoin  # Use Python's built-in URL parsing

""" compability issue with werkzeug
# Replace the import line with this conditional import
try:
    from werkzeug.urls import url_parse
except ImportError:
    # For newer versions of Werkzeug (>=2.0.0)
    from urllib.parse import urlparse as url_parse
"""
    
# Create a Blueprint named 'views'
bp = Blueprint('views', __name__)

def is_safe_url(target):
    """Check if the target URL is safe to redirect to (same host)"""
    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))
    return test_url.scheme in ('http', 'https') and \
           ref_url.netloc == test_url.netloc

@bp.route('/')
@bp.route('/index')
@login_required # This decorator ensures only logged-in users can access this page
def index():
    """The main dashboard page after login."""
    # This mimics the basicLoads() logic from csysadmin.php
    # 1. Get the main navigation menu for the current user
    # TODO: We need to get the user's role_id to properly filter menus.
    # For now, we'll just pass a placeholder role_id (e.g., 1 for admin).
    # This is a temporary simplification until we build the Role model.
    main_menus = Menu.get_main_menus_for_user(role_id=1)

    # 2. Prepare the data to pass to the template, just like in PHP
    data = {
        'title': 'Main Page',
        'menu': main_menus,  # This corresponds to $data['menu'] in PHP
        'session_name': current_user.username # This corresponds to $strUserName
    }
    # 3. Load the view, passing the data
    return render_template('main/corporate.html', title='Dashboard')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    # If user is already logged in, redirect them to the main page
    if current_user.is_authenticated:
        return redirect(url_for('views.index'))
    
    # Handle form submission
    if request.method == 'POST':
        username = request.form.get('txtUserName')
        password = request.form.get('txtPassword')
        
        # 1. Find the user in the database
        user = User.find_by_username(username)
        
        # 2. Check if user exists and password is correct
        if user is None or not user.check_password(password):
            flash('Invalid username or password. Please try again.')
            return redirect(url_for('views.login'))
        
        # 3. If checks pass, log the user in
        login_user(user)
        flash(f'Welcome {user.username}! You are now logged in.')
        
        # 4. Handle 'next' parameter for redirecting after login
        next_page = request.args.get('next')
        # Check if 'next' is a relative URL for security
        if not next_page or urlparse(next_page).netloc != '':
            next_page = url_for('views.index')
            return redirect(next_page)
    
    # If it's a GET request, just show the login form
    return render_template('login.html', title='Sign In')

# Logout route
@bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.')
    return redirect(url_for('views.index'))
