from app import db

class Menu(db.Model):
    """Menu model that maps to a menus table in MySQL."""
    __tablename__ = 'menus'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    controller = db.Column(db.String(64))
    parent_id = db.Column(db.Integer, default=0)
    is_show = db.Column(db.Boolean, default=True)
    lock = db.Column(db.Integer)

    def __repr__(self):
        return f'<Menu {self.name}>'

    # ---------------- CLASS METHODS ----------------
    @classmethod
    def get_main_menus_for_user(cls, role_id):
        """Gets the main menu items (parent_id=0) accessible for a given role_id.
        This is a simplified version for now.
        """
        # TODO: Implement proper role-based filtering
        # For now, return all main menus that are meant to be shown
        return cls.query.filter_by(parent_id=0, is_show=True).all()

    def to_dict(self):
        """Converts the menu object to a dictionary for easy use in templates."""
        return {
            'id': self.id,
            'name': self.name,
            'controller': self.controller,
            'parent_id': self.parent_id,
            'is_show': self.is_show,
            'lock': self.lock
        }
