import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-raising-star'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+mysqlconnector://ucode:Password.1@localhost/code321'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Engine options for newer mysql-connector versions
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_recycle': 300,
        'pool_pre_ping': True,
        'connect_args': {
            'auth_plugin': 'caching_sha2_password'
        }
    }

# Fallback to SQLite if MySQL is not available
if os.environ.get('USE_SQLITE_FALLBACK'):
    Config.SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'app.db')
    Config.SQLALCHEMY_ENGINE_OPTIONS = {}
