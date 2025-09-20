"""
Application Blueprint - User Profile and Reporting Routes

This module defines the routes for core application functionalities accessible
to end-users, such as viewing dashboards and managing personal configurations.
It is distinct from the 'admin' blueprint, which handles system-wide management.
"""
from flask import current_app
from flask import Blueprint, render_template, abort, flash
from flask import Blueprint, render_template, abort, flash, request, redirect, url_for
from flask_login import login_required, current_user
from app.models.bank import BankAvailable, BankRegistered
from app.extensions import db
from app.models.audit_log import AuditLog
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

            # Load the encryption key from the Flask app's configuration.
            key = current_app.config.get('ENCRYPTION_KEY')
            if not key or not isinstance(key, str):
                logger.error("ENCRYPTION_KEY is not set in the application configuration.")
                flash('A server configuration error occurred. Please contact an administrator.', 'danger')
                return redirect(url_for('application.app_configuration'))

            # Fernet requires the key to be bytes.
            fernet = Fernet(key.encode('utf-8'))
            encrypted_password = fernet.encrypt(password.encode('utf-8'))

            new_registrations = []
            for bank_id in selected_bank_ids:
                # Optional: Check if a configuration for this user and bank already exists
                # and decide whether to update it or prevent duplicates.
                new_registration = BankRegistered(
                    user_id=current_user.userid,
                    bank_id=int(bank_id),
                    email=email,
                    created_at=db.func.current_timestamp(),
                    password_encrypted=encrypted_password.decode('utf-8') # Store as string
                )
                new_registrations.append(new_registration)
                print(f"Added registration for bank_id {bank_id} for user {current_user.userid}")
            
            db.session.add_all(new_registrations)
            db.session.commit()

            # --- Audit Trail Logging ---
            # After a successful commit, log each new registration.
            for reg in new_registrations:
                log_audit_trail(
                    user_id=current_user.userid,
                    action='CREATE',
                    table_name='bank_registered',
                    record_id=reg.id,
                    new_values={
                        'user_id': reg.user_id,
                        'bank_id': reg.bank_id,
                        'email': reg.email
                    }
                )

            logger.info(f"User '{current_user.username}' successfully registered email config for banks: {selected_bank_ids}.")
            flash('Email configuration saved successfully!', 'success')

        except Exception as e:
            db.session.rollback()
            logger.error(f"Error saving email configuration for user '{current_user.username}': {e}")
            print(f"Error: {e}")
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

def log_audit_trail(user_id, action, table_name, record_id, old_values=None, new_values=None):
    """
    Helper function to log an event to the audit trail.

    This function centralizes audit logging. It's wrapped in a try/except block
    to ensure that a failure in logging does not interrupt the primary user action.

    Args:
        user_id (int): The ID of the user performing the action.
        action (str): The type of action (e.g., 'CREATE', 'UPDATE', 'DELETE').
        table_name (str): The database table affected.
        record_id (int): The primary key of the record affected.
        old_values (dict, optional): A dictionary of the data before the change.
        new_values (dict, optional): A dictionary of the data after the change.
    """
    try:
        audit_log = AuditLog(
            user_id=user_id,
            action=action,
            table_name=table_name,
            record_id=record_id,
            old_values=str(old_values) if old_values else None,
            new_values=str(new_values) if new_values else None,
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent')
        )
        db.session.add(audit_log)
        db.session.commit()
    except Exception as e:
        # Log the failure but do not re-raise the exception, as auditing
        # should not block the main application flow.
        logger.error(f"Failed to log audit trail for action '{action}' by user '{user_id}': {e}", exc_info=True)