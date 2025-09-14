"""
Admin Blueprint - User and System Management Routes

This module contains all the routes for the admin panel, including user management,
role management, and system diagnostics. It enforces role-based access control (RBAC)
for each endpoint to ensure security and proper authorization.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db
from app.models.user import User
from app.models.role import Role
from app.models.role import Permission
from app.models.audit_log import AuditLog
from app.forms.user_edit_form import UserEditForm
import logging

# Create blueprint
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Configure logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# --- User Management Routes ---

@admin_bp.route('/users')
@login_required
def user_management():
    """
    Displays the main user management page, listing all users.

    This view is the central hub for user administration. It requires the
    'user_read' permission. If the user lacks this permission, a 403 Forbidden
    error is triggered.
    """
    logger.debug(f"User '{current_user.username}' accessed /admin/users") # Debug log
    # Permission Check: Ensure the current user can view the user list.
    # This uses the granular 'user_read' permission, aligning with RBAC best practices.
    if not current_user.has_permission('user_read'):
        logger.warning(
            f"Permission Denied: User '{current_user.username}' "
            f"attempted to access /admin/users without 'user_read' permission."
        )
        abort(403)  # Use abort(403) for permission denied errors.

    try:
        # Fetch all users from the database.
        # For large systems, consider adding pagination here.
        users = User.query.all()
        logger.info(f"User '{current_user.username}' accessed user management. Found {len(users)} users.")
        return render_template('admin/users.html', users=users)

    except Exception as e:
        # Graceful error handling for database or other unexpected issues.
        logger.error(f"Error loading user management page: {e}", exc_info=True)
        flash('An unexpected error occurred while loading the user list. Please contact support.', 'danger')
        return redirect(url_for('views.index'))

@admin_bp.route('/users/add', methods=['GET', 'POST'])  # Add user route
@login_required
def add_user():
    """
    Handles the creation of a new user.
    Requires 'user_create' permission.
    """
    if not current_user.has_permission('user_create'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /admin/users/add.")
        abort(403)

    if request.method == 'POST':
        try:
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            roleid = request.form.get('roleid')

            # A more robust solution would use a WTForms class for validation
            if not all([username, email, password, roleid]):
                flash('Username, Email, Password, and Role are required fields.', 'danger')
            elif User.query.filter_by(username=username).first():
                flash('Username already exists.', 'danger')
            elif User.query.filter_by(email=email).first():
                flash('Email address already in use.', 'danger')
            else:
                new_user = User(
                    username=username,
                    email=email,
                    first_name=request.form.get('first_name'),
                    last_name=request.form.get('last_name'),
                    roleid=int(roleid),
                    is_active=True  # New users are active by default
                )
                new_user.set_password(password)
                db.session.add(new_user)
                db.session.commit()

                log_audit_trail(
                    user_id=current_user.userid,
                    action='CREATE',
                    table_name='tUser',
                    record_id=new_user.userid,
                    new_values={'username': new_user.username, 'email': new_user.email, 'roleid': new_user.roleid}
                )
                flash('User created successfully!', 'success')
                return redirect(url_for('admin.user_management'))

        except Exception as e:
            db.session.rollback()
            logger.error(f"Error adding new user: {e}", exc_info=True)
            flash('An error occurred while adding the user. Please try again.', 'danger')

    # For GET request, or if POST validation fails, render form with roles
    roles = Role.query.order_by(Role.role_name).all()
    return render_template('admin/add_user.html', roles=roles)
    logger.debug(f"User '{current_user.username}' accessed add user page.") # Debug log

@admin_bp.route('/edit_user/<int:user_id>', methods=['GET', 'POST'])
@login_required
def edit_user(user_id):
    """
    Displays the form to edit an existing user and handles the update.
    Requires 'user_update' permission.
    """
    if not current_user.has_permission('user_update'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to edit user ID {user_id}.")
        abort(403)
    
    # Fetch the user or return a 404 if not found.
    user = User.query.get_or_404(user_id)
    form = UserEditForm(obj=user)

    # Populate role choices
    form.roleid.choices = [(role.role_id, role.role_name) for role in Role.query.all()]
    
    # Process form submission if validation passes.
    if form.validate_on_submit():
        try:
            # Capture the state of the user object BEFORE changes for the audit trail.
            original_values = {
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'roleid': user.roleid,
                'is_active': user.is_active
            }
            
            # Apply the updated data from the form to the user object.
            user.username = form.username.data
            user.email = form.email.data
            user.first_name = form.first_name.data
            user.last_name = form.last_name.data
            user.roleid = form.roleid.data
            user.is_active = form.is_active.data
            
            # Securely update the password only if a new one was entered.
            if form.password.data:
                user.set_password(form.password.data)
            
            # Commit the transaction to the database.
            db.session.commit()
            
            # Log the successful update action for security and compliance.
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
            return redirect(url_for('admin.user_management')) # Redirect back to the user list.
            
        except Exception as e:
            # If any error occurs, roll back the database session to prevent partial updates.
            db.session.rollback()
            logger.error(f"Error updating user {user_id}: {e}", exc_info=True)
            flash('Error updating user. Please try again.', 'danger')
    
    return render_template('admin/edit_user.html', form=form, user=user)

def log_audit_trail(user_id, action, table_name, record_id, old_values=None, new_values=None):
    """
    Helper function to log an event to the audit trail.

    This function centralizes audit logging. It's wrapped in a try/except block
    to ensure that a failure in logging does not interrupt the primary user action.

    Args:
        user_id (int): The ID of the user performing the action.
        action (str): The type of action (e.g., 'CREATE', 'UPDATE', 'DELETE', 'LOGIN').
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
            old_values=str(old_values) if old_values else None, # Stored as string
            new_values=str(new_values) if new_values else None, # Stored as string
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent')
        )
        
        db.session.add(audit_log)
        db.session.commit()
        
    except Exception as e:
        # Log the failure but do not re-raise the exception, as auditing
        # should not block the main application flow.
        logger.error(f"Failed to log audit trail for action '{action}' by user '{user_id}': {e}", exc_info=True)

# --- Role & Permission Management ---

@admin_bp.route('/roles', methods=['GET', 'POST'])
@login_required
def manage_roles():
    """
    Manages role-based permissions.
    
    GET: Displays a matrix of roles and their assigned permissions.
    POST: Updates permissions for a given role.
    
    Requires 'user_manage_roles' permission, typically reserved for Super Administrators.
    """
    # This permission is granted to the Super Administrator role by default.
    if not current_user.has_permission('user_manage_roles'):
        logger.warning(
            f"Permission Denied: User '{current_user.username}' "
            f"attempted to access /admin/roles without 'user_manage_roles' permission."
        )
        abort(403)

    if request.method == 'POST':
        try:
            role_id = request.form.get('role_id')
            # Use `getlist` to capture all checked permission IDs for the role
            assigned_permission_ids = set(map(int, request.form.getlist(f'permissions_{role_id}')))
            
            role = Role.query.get_or_404(role_id)
            
            # Get current permissions for audit logging
            original_permission_ids = {p.permission_id for p in role.permissions}
            
            if original_permission_ids != assigned_permission_ids:
                # Efficiently update permissions
                role.permissions = Permission.query.filter(Permission.permission_id.in_(assigned_permission_ids)).all()
                db.session.commit()

                # Log the change to the audit trail
                log_audit_trail(
                    user_id=current_user.userid,
                    action='UPDATE_ROLE_PERMISSIONS',
                    table_name='role_permissions',
                    record_id=role.role_id,
                    old_values={'permissions': sorted(list(original_permission_ids))},
                    new_values={'permissions': sorted(list(assigned_permission_ids))}
                )
                flash(f"Permissions for role '{role.role_name}' updated successfully.", 'success')
            else:
                flash(f"No changes detected for role '{role.role_name}'.", 'info')

        except Exception as e:
            db.session.rollback()
            logger.error(f"Error updating role permissions: {e}", exc_info=True)
            flash('An error occurred while updating permissions. Please try again.', 'danger')
        
        return redirect(url_for('admin.manage_roles'))

    # For GET request, prepare data for the template
    try:
        roles = Role.query.order_by(Role.role_id).all()
        permissions = Permission.query.order_by(Permission.category, Permission.permission_name).all()
        
        # Group permissions by category for a cleaner UI
        permissions_by_category = {}
        for p in permissions:
            permissions_by_category.setdefault(p.category, []).append(p)
            
        return render_template('admin/roles.html', roles=roles, permissions_by_category=permissions_by_category)
    except Exception as e:
        logger.error(f"Error loading role management page: {e}", exc_info=True)
        flash('An unexpected error occurred while loading the roles page.', 'danger')
        return redirect(url_for('views.index'))

# --- System Diagnostic Routes ---

@admin_bp.route('/debug/routes')
@login_required
def debug_routes():
    """
    A diagnostic endpoint to display all registered routes in the application.
    
    This is extremely useful for debugging routing issues. It should be
    protected and only accessible to super administrators in a production environment.
    """
    if not current_user.is_super_admin(): # Assumes a method like this exists on the User model
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to access /debug/routes.")
        abort(403)

    from flask import current_app
    routes = []
    for rule in current_app.url_map.iter_rules():
        routes.append({
            'endpoint': rule.endpoint,
            'rule': str(rule),
            'methods': list(rule.methods)
        })
    
    # Sort by endpoint for better readability
    routes.sort(key=lambda x: x['endpoint'])
    
    return render_template('admin/debug_routes.html', routes=routes)


@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    """
    Deletes a user (soft delete by default).
    
    Requires 'user_delete' permission. This action is restricted to POST requests
    to prevent accidental deletion via simple links (CSRF protection).
    """
    if not current_user.has_permission('user_delete'):
        logger.warning(f"Permission Denied: User '{current_user.username}' attempted to delete user ID {user_id}.")
        abort(403)
    
    # Prevent a user from deleting themselves
    if user_id == current_user.userid:
        logger.warning(f"Action Blocked: User '{current_user.username}' attempted to delete their own account.")
        flash('You cannot delete your own account.', 'danger')
        return redirect(url_for('admin.user_management'))
    try:
        user = User.query.get_or_404(user_id)
        
        if user.is_active:
            # --- SOFT DELETE (DEACTIVATE) ---
            # If the user is active, the first click deactivates them.
            user.is_active = False
            log_audit_trail(
                user_id=current_user.userid,
                action='DEACTIVATE',
                table_name='tUser',
                record_id=user.userid,
                old_values={'is_active': True},
                new_values={'is_active': False}
            )
            db.session.commit()
            flash(f"User '{user.username}' has been deactivated.", 'success')
        else:
            # --- HARD DELETE (PERMANENTLY REMOVE) ---
            # If the user is already inactive, the second click deletes them permanently.
            log_audit_trail(
                user_id=current_user.userid,
                action='HARD_DELETE',
                table_name='tUser',
                record_id=user.userid,
                old_values={
                    'username': user.username,
                    'email': user.email,
                    'is_active': user.is_active
                },
                new_values=None
            )
            db.session.delete(user)
            db.session.commit()
            flash(f"User '{user.username}' has been permanently deleted.", 'success')
        
    except Exception as e:
        # Roll back in case of error.
        db.session.rollback()
        logger.error(f"Error deleting user {user_id}: {e}", exc_info=True)
        flash('Error deleting user. Please try again.', 'danger')
    
    return redirect(url_for('admin.user_management'))