from flask import Blueprint, render_template, request, flash, redirect, url_for, jsonify
from flask_login import login_required, current_user
from app.extensions import db  # Changed import
from app.models import User, Role

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
@login_required
def require_admin_access():
    """Check if user has admin access before allowing access to admin routes"""
    if not current_user.has_permission('user_read'):
        flash('Access denied. You do not have permission to access this area.', 'danger')
        return redirect(url_for('views.index'))

@admin_bp.route('/users')
def user_management():
    """User management main page"""
    users = User.get_all_users()
    roles = Role.query.all()
    return render_template('admin/users.html', users=users, roles=roles)

@admin_bp.route('/users/add', methods=['GET', 'POST'])
def add_user():
    """Add new user"""
    if not current_user.has_permission('user_create'):
        flash('Access denied. You need user creation permission.', 'danger')
        return redirect(url_for('admin.user_management'))
    
    roles = Role.query.all()
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        role_id = request.form.get('role_id')
        password = request.form.get('password')
        
        if User.username_exists(username):
            flash('Username already exists!', 'danger')
            return render_template('admin/add_user.html', roles=roles)
        
        try:
            new_user = User(
                username=username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                roleid=role_id
            )
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            flash('User created successfully!', 'success')
            return redirect(url_for('admin.user_management'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating user: {str(e)}', 'danger')
    
    return render_template('admin/add_user.html', roles=roles)

@admin_bp.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    """Edit user"""
    if not current_user.has_permission('user_update'):
        flash('Access denied. You need user update permission.', 'danger')
        return redirect(url_for('admin.user_management'))
    
    user = User.find_by_id(user_id)
    roles = Role.query.all()
    
    if not user:
        flash('User not found!', 'danger')
        return redirect(url_for('admin.user_management'))
    
    if request.method == 'POST':
        user.email = request.form.get('email')
        user.first_name = request.form.get('first_name')
        user.last_name = request.form.get('last_name')
        user.roleid = request.form.get('role_id')
        user.is_active = 'is_active' in request.form
        
        if request.form.get('password'):
            user.set_password(request.form.get('password'))
        
        try:
            db.session.commit()
            flash('User updated successfully!', 'success')
            return redirect(url_for('admin.user_management'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating user: {str(e)}', 'danger')
    
    return render_template('admin/edit_user.html', user=user, roles=roles)

@admin_bp.route('/users/delete/<int:user_id>')
def delete_user(user_id):
    """Delete user (soft delete)"""
    if not current_user.has_permission('user_delete'):
        flash('Access denied. You need user delete permission.', 'danger')
        return redirect(url_for('admin.user_management'))
    
    user = User.find_by_id(user_id)
    if user:
        user.is_active = False
        db.session.commit()
        flash('User deleted successfully!', 'success')
    else:
        flash('User not found!', 'danger')
    
    return redirect(url_for('admin.user_management'))

@admin_bp.route('/roles')
def role_management():
    """Role and permission management"""
    if not current_user.has_permission('user_manage_roles'):
        flash('Access denied. You need role management permission.', 'danger')
        return redirect(url_for('admin.user_management'))
    
    roles = Role.query.all()
    return render_template('admin/roles.html', roles=roles)
