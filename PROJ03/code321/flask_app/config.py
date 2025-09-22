import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    # Load encryption key from environment or generate one.
    # The key in .env should be a base64-encoded 32-byte key.
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY') or Fernet.generate_key().decode('utf-8')
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-raising-star'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://ucode:Password.1@localhost/code321'

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Engine options for newer mysql-connector versions
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_recycle': 300,
        'pool_pre_ping': True,
    }

# Fallback to SQLite if MySQL is not available
if os.environ.get('USE_SQLITE_FALLBACK'):
    Config.SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'app.db')
    Config.SQLALCHEMY_ENGINE_OPTIONS = {}
