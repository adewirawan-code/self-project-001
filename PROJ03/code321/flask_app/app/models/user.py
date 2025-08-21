from flask_login import UserMixin
from app import mongo
from bson import ObjectId
import bcrypt

class User(UserMixin): # <<< Add UserMixin here
    """A class to represent a user and handle all database interactions for the users collection."""

    # Class-level collection name
    collection = mongo.db.users  # This will create/access the 'users' collection

    def __init__(self, username, email, role_id, password_hash=None, is_login=False, _id=None):
        self._id = _id
        self.username = username
        self.email = email
        self.role_id = role_id
        self.password_hash = password_hash
        self.is_login = is_login

    def save(self):
        """Inserts a new user into the database."""
        user_data = {
            "username": self.username,
            "email": self.email,
            "role_id": self.role_id,
            "password_hash": self.password_hash,
            "is_login": self.is_login
        }
        result = self.collection.insert_one(user_data)
        self._id = result.inserted_id
        return self._id

    def set_password(self, password):
        """Generates a secure bcrypt hash of the password and stores it."""
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password_bytes, salt).decode('utf-8')

    def check_password(self, password):
        """Validates a password against the stored hash."""
        if not self.password_hash:
            return False
        password_bytes = password.encode('utf-8')
        existing_hash = self.password_hash.encode('utf-8')
        return bcrypt.checkpw(password_bytes, existing_hash)

    # adding new method
    def get_id(self):
        """Required by Flask-Login. Returns the unique identifier for the user (as a string)."""
        return str(self._id) if self._id else None

    # ---------------- CLASS METHODS (to query the collection) ----------------
    @classmethod
    def find_by_username(cls, username):
        """Finds a user by their username. Returns a User object or None."""
        user_data = cls.collection.find_one({"username": username})
        if user_data:
            # Convert the MongoDB document into a User object
            return cls._from_document(user_data)
        return None

    @classmethod
    def find_by_id(cls, user_id):
        """Finds a user by their _id. Returns a User object or None."""
        user_data = cls.collection.find_one({"_id": ObjectId(user_id)})
        if user_data:
            return cls._from_document(user_data)
        return None

    @classmethod
    def get_all_users(cls):
        """Gets a list of all users, similar to userAdmin->generateUserTable()."""
        users = []
        for user_data in cls.collection.find({}):
            # We might not want all fields for a list view
            user = {
                "id": str(user_data["_id"]),
                "username": user_data["username"],
                "email": user_data["email"],
                "role_id": user_data["role_id"]
            }
            users.append(user)
        return users

    @classmethod
    def username_exists(cls, username):
        """Checks if a username already exists. Returns True or False."""
        return cls.collection.count_documents({"username": username}) > 0

    # ---------------- HELPER METHOD ----------------
    @classmethod
    def _from_document(cls, user_document):
        """Private helper to create a User object from a MongoDB document."""
        return cls(
            _id=user_document["_id"],
            username=user_document["username"],
            email=user_document["email"],
            role_id=user_document["role_id"],
            password_hash=user_document.get("password_hash"), # Use .get() for optional fields
            is_login=user_document.get("is_login", False)
        )
