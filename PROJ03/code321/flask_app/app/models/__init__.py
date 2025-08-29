# Import all models to make them available at the package level
from app.models.user import User
from app.models.role import Role, Permission, RolePermission, MenuItem
from app.models.audit_log import AuditLog

__all__ = ['User', 'Role', 'Permission', 'RolePermission', 'MenuItem', 'AuditLog']

# This will allow us to import directly from app.models later
# from app.models import User
#__all__ = ['User', 'Menu']
