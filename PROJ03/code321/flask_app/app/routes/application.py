"""
Application Blueprint - User Profile and Reporting Routes

This module contains routes for general application features that are not
part of the admin panel, such as user profiles and custom reports.
"""

from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user
import logging

# Create blueprint
application_bp = Blueprint('application', __name__, url_prefix='/app')

# Configure logger
logger = logging.getLogger(__name__)

@application_bp.route('/profile')
@login_required
def user_profile():
    """
    Displays the user's own profile page.
    Requires 'view_user_profile' permission.
    """
    if not current_user.has_permission('view_user_profile'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /app/profile.")
        abort(403)
    
    return render_template('application/profile.html', title='User Profile')

@application_bp.route('/reports')
@login_required
def reporting():
    """
    Displays the application-specific reporting page.
    Requires 'view_application_reports' permission.
    """
    if not current_user.has_permission('view_application_reports'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /app/reports.")
        abort(403)
        
    return render_template('application/reporting.html', title='Reporting')