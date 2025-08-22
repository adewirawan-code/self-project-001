import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    # ------- NO LONGER USE FOR MONGODB (keep for history purposes) ------------
    # SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-code321'
    # MongoDB configuration. We'll use a local MongoDB for now.
    # The connection URI will be read from an environment variable for security.
    # MONGO_URI = os.environ.get('MONGO_URI') or 'mongodb://localhost:27017/code321'

    # SQLAlchemy configuration for MySQL
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-code321'
    # SQLAlchemy configuration for MySQL
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+mysqlconnector://ucode:password@localhost/code321'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
