from app import create_app, db
from app.models import User, Role, Permission, MenuItem

app = create_app()
app.app_context().push()

# Create all tables
db.create_all()

print("✅ Database tables created successfully!")

# Exit
exit()
