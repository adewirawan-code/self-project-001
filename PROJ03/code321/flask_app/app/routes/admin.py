from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db
from app.models.user import User
from app.models.role import Role
from app.models.audit_log import AuditLog
from app.forms.user_edit_form import UserEditForm
import logging

# Create blueprint
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Configure logger
logger = logging.getLogger(__name__)

@admin_bp.route('/users')
@login_required
def user_management():
    if not current_user.has_permission('manage_users'):
        abort(403)
    
    users = User.query.all()
    return render_template('admin/users.html', users=users)

@admin_bp.route('/users/add', methods=['GET', 'POST'])  # Add user route
@login_required
def add_user():
    if not current_user.has_permission('manage_users'):
        abort(403)
    
    # You'll need to implement this function
    return render_template('admin/add_user.html')

@admin_bp.route('/edit_user/<int:user_id>', methods=['GET', 'POST'])
@login_required
def edit_user(user_id):
    if not current_user.has_permission('manage_users'):
        abort(403)
    
    user = User.query.get_or_404(user_id)
    form = UserEditForm(obj=user)

    # Populate role choices
    form.roleid.choices = [(role.role_id, role.role_name) for role in Role.query.all()]
    
    if form.validate_on_submit():
        try:
            # Store original values for audit logging
            original_values = {
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'roleid': user.roleid,
                'is_active': user.is_active
            }
            
            # Update user data
            user.username = form.username.data
            user.email = form.email.data
            user.first_name = form.first_name.data
            user.last_name = form.last_name.data
            user.roleid = form.roleid.data
            user.is_active = form.is_active.data
            
            # Update password if provided
            if form.password.data:
                user.set_password(form.password.data)
            
            # Commit changes to database
            db.session.commit()
            
            # Log the audit trail
            log_audit_trail(
                user_id=current_user.userid,
                action='UPDATE',
                table_name='tUser',
                record_id=user.userid,
                old_values=original_values,
                new_values={
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'roleid': user.roleid,
                    'is_active': user.is_active
                }
            )
            
            flash('User updated successfully!', 'success')
            return redirect(url_for('admin.user_management'))
            
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error updating user: {str(e)}")
            flash('Error updating user. Please try again.', 'danger')
    
    return render_template('admin/edit_user.html', form=form, user=user)

def log_audit_trail(user_id, action, table_name, record_id, old_values=None, new_values=None):
    """
    Log changes to the audit trail table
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
        logger.error(f"Error logging audit trail: {str(e)}")
        # Don't raise exception as we don't want to interrupt the main operation

# Debugging Route to List All Routes
@admin_bp.before_app_first_request
def list_routes():
    """List all registered routes for debugging"""
    from flask import current_app
    print("=== Registered Routes ===")
    for rule in current_app.url_map.iter_rules():
        print(f"{rule.endpoint}: {rule.rule}")
    print("=========================")