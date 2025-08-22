import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-code321'
    # MongoDB configuration. We'll use a local MongoDB for now.
    # The connection URI will be read from an environment variable for security.
    MONGO_URI = os.environ.get('MONGO_URI') or 'mongodb://localhost:27017/code321'
