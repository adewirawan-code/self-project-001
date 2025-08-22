from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user, login_user, logout_user, login_required
from app.models import User
from werkzeug.urls import url_parse

# Create a Blueprint named 'views'
bp = Blueprint('views', __name__)

@bp.route('/')
@bp.route('/index')
@login_required # This decorator ensures only logged-in users can access this page
def index():
    # This will be our main dashboard later. For now, just a placeholder.
    return f'<h1>Welcome, {current_user.username}!</h1><p>This is the main page.</p>'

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
        if not next_page or url_parse(next_page).netloc != '':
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