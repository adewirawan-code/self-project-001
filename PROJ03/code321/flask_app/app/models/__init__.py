#from PROJ03.code321.flask_app.app.models.user_2 import User
#from app.models.menu import Menu
from app.models.user import User
from app.models.role import Role, Permission, RolePermission, MenuItem

__all__ = ['User', 'Role', 'Permission', 'RolePermission', 'MenuItem']

# This will allow us to import directly from app.models later
# from app.models import User
#__all__ = ['User', 'Menu']
