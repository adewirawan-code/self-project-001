"""
Application Blueprint - User Profile and Reporting Routes

This module defines the routes for core application functionalities accessible
to end-users, such as viewing dashboards and managing personal configurations.
It is distinct from the 'admin' blueprint, which handles system-wide management.
"""

from flask import Blueprint, render_template, abort, flash
from flask import Blueprint, render_template, abort, flash, request, redirect, url_for
from flask_login import login_required, current_user
from app.models.bank import BankAvailable, BankRegistered
from app.extensions import db
import logging
from cryptography.fernet import Fernet
import os # For handling encryption key

# Create blueprint
# The 'application' blueprint organizes all user-facing application routes under the '/app' prefix.
application_bp = Blueprint('application', __name__, url_prefix='/app')

# Configure logger
logger = logging.getLogger(__name__)

@application_bp.route('/configuration', methods=['GET', 'POST'])
@login_required
def app_configuration():
    """
    Displays the user's application configuration page.

    This endpoint allows users to manage their specific application settings.
    Access is controlled by the 'app_conf' permission, ensuring that only
    authorized users can view this page.
    """
    # Enforce RBAC: Abort with a 403 Forbidden error if the user lacks permission.
    if not current_user.has_permission('app_conf'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /app/configuration.")
        abort(403)

    if request.method == 'POST':
        try:
            selected_bank_ids = request.form.getlist('bankSelection')
            email = request.form.get('emailAddress')
            password = request.form.get('emailPassword')
            
            if not all([selected_bank_ids, email, password]):
                flash('All fields are required.', 'warning')
                return redirect(url_for('application.app_configuration'))

            # Use the correct encryption key from your app's configuration.
            # Ensure your config.py has an ENCRYPTION_KEY variable.
            # Example: ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY') or Fernet.generate_key()
            key = os.environ.get('ENCRYPTION_KEY').encode()
            encrypted_password = Fernet(key).encrypt(password.encode())

            for bank_id in selected_bank_ids:
                # Optional: Check if a configuration for this user and bank already exists
                # and decide whether to update it or prevent duplicates.
                new_registration = BankRegistered(
                    user_id=current_user.userid,
                    bank_id=int(bank_id),
                    email=email,
                    password=encrypted_password # Use encrypted_password for real encryption
                )
                db.session.add(new_registration)
                print(f"Added registration for bank_id {bank_id} for user {current_user.userid}")
            
            db.session.commit()
            logger.info(f"User '{current_user.username}' successfully registered email config for banks: {selected_bank_ids}.")
            flash('Email configuration saved successfully!', 'success')

        except Exception as e:
            db.session.rollback()
            logger.error(f"Error saving email configuration for user '{current_user.username}': {e}")
            flash('An error occurred while saving the configuration. Please try again.', 'danger')
        
        return redirect(url_for('application.app_configuration'))

    try:
        # Query the database for active banks   
        active_banks = BankAvailable.query.filter_by(is_active=True).order_by(BankAvailable.name).all()
    except Exception as e:
        logger.error(f"Could not fetch banks from database: {e}")
        active_banks = []
        flash("Error loading bank list.", "danger")

    return render_template(
        'application/app_configuration.html',
        title='App Configuration',
        banks=active_banks # Pass the list of banks to the template
    )   

@application_bp.route('/dashboard')
@login_required
def dashboard():
    """
    Displays the application-specific dashboard page.

    This is the main dashboard for the application, providing users with
    key metrics and information. Access requires the 'app_dash' permission.
    Requires 'app_conf' permission.
    """
    # Enforce RBAC: Abort with a 403 Forbidden error if the user lacks permission.
    if not current_user.has_permission('app_dash'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /app/dashboard.")
        abort(403)
        
    # Render the dashboard template.
    return render_template('application/dashboard.html', title='Dashboard')