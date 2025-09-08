"""
Centralized audit logging utility for tracking user activities.
"""

from app.extensions import db
from flask import request
import json
from datetime import datetime

class AuditLogger:
    @staticmethod
    def log_action(user_id, username, action_type, table_name, record_id=None, 
                  old_values=None, new_values=None, changes_text=None):
        """
        Log user action to audit trail.
        
        Args:
            user_id: ID of the user performing the action
            username: Username for quick reference
            action_type: CREATE, UPDATE, DELETE, LOGIN, LOGOUT
            table_name: Database table affected
            record_id: ID of the affected record
            old_values: Previous values (for updates)
            new_values: New values (for updates/creates)
            changes_text: Human-readable description of changes
        """
        try:
            from app.models import AuditLog  # We'll create this model
            
            # Get client information
            ip_address = request.remote_addr if request else '0.0.0.0'
            user_agent = request.headers.get('User-Agent') if request else ''
            
            # Create audit log entry
            audit_log = AuditLog(
                user_id=user_id,
                username=username,
                action_type=action_type,
                table_name=table_name,
                record_id=record_id,
                ip_address=ip_address,
                user_agent=user_agent,
                old_values=json.dumps(old_values) if old_values else None,
                new_values=json.dumps(new_values) if new_values else None,
                changes_text=changes_text
            )
            
            db.session.add(audit_log)
            db.session.commit()
            
        except Exception as e:
            # Don't break the application if audit logging fails
            print(f"Audit logging failed: {e}")
            db.session.rollback()

    @staticmethod
    def log_user_update(current_user, target_user, old_data, new_data):
        """Helper method specifically for user updates."""
        changes = []
        
        for field in ['username', 'email', 'first_name', 'last_name', 'roleid', 'is_active']:
            if old_data.get(field) != new_data.get(field):
                changes.append(f"{field}: {old_data.get(field)} → {new_data.get(field)}")
        
        AuditLogger.log_action(
            user_id=current_user.userid,
            username=current_user.username,
            action_type='UPDATE',
            table_name='tUser',
            record_id=target_user.userid,
            old_values=old_data,
            new_values=new_data,
            changes_text='; '.join(changes) if changes else 'No changes detected'
        )

    @staticmethod # Log user creation
    def log_user_creation(current_user, new_user):
        """Log user creation."""
        AuditLogger.log_action(
            user_id=current_user.userid,
            username=current_user.username,
            action_type='CREATE',
            table_name='tUser',
            record_id=new_user.userid,
            new_values={
                'username': new_user.username,
                'email': new_user.email,
                'roleid': new_user.roleid,
                'is_active': new_user.is_active
            },
            changes_text=f"Created user {new_user.username}"
        )

    @staticmethod # Log user deletion
    def log_user_deletion(current_user, deleted_user):
        """Log user deletion."""
        AuditLogger.log_action(
            user_id=current_user.userid,
            username=current_user.username,
            action_type='DELETE',
            table_name='tUser',
            record_id=deleted_user.userid,
            old_values={
                'username': deleted_user.username,
                'email': deleted_user.email
            },
            changes_text=f"Deleted user {deleted_user.username}" 
        )