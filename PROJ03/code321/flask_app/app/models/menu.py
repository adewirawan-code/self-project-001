from app import mongo
from bson import ObjectId

class Menu:
    """A class to represent a menu item and handle related database interactions."""

    collection = mongo.db.menus  # This will access the 'menus' collection

    def __init__(self, name, controller, parent_id=0, is_show=True, lock=None, _id=None):
        self._id = _id
        self.name = name
        self.controller = controller
        self.parent_id = parent_id
        self.is_show = is_show
        self.lock = lock

    def save(self):
        """Inserts a new menu item into the database."""
        menu_data = {
            "name": self.name,
            "controller": self.controller,
            "parent_id": self.parent_id,
            "is_show": self.is_show,
            "lock": self.lock
        }
        result = self.collection.insert_one(menu_data)
        self._id = result.inserted_id
        return self._id

    # ---------------- CLASS METHODS ----------------
    @classmethod
    def get_main_menus_for_user(cls, role_id):
        """Gets the main menu items (parent_id=0) accessible for a given role_id.
        This is a placeholder. The original logic was a complex SQL join.
        For now, we'll just get all main menus. We will implement the full
        role-based logic later after we design the permissions system.
        """
        # TODO: Implement the full role-based filtering like in validateLogin->getMenu()
        # For now, let's just get all main menus that are meant to be shown
        menus = []
        for menu_data in cls.collection.find({"parent_id": 0, "is_show": True}):
            menu = {
                "id": str(menu_data["_id"]),
                "name": menu_data["name"],
                "controller": menu_data["controller"]
            }
            menus.append(menu)
        return menus

    @classmethod
    def _from_document(cls, menu_document):
        """Private helper to create a Menu object from a MongoDB document."""
        return cls(
            _id=menu_document["_id"],
            name=menu_document["name"],
            controller=menu_document["controller"],
            parent_id=menu_document.get("parent_id", 0),
            is_show=menu_document.get("is_show", True),
            lock=menu_document.get("lock")
        )