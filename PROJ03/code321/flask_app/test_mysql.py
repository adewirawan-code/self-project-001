#!/usr/bin/env python3
"""
Test MySQL connection with proper authentication for newer mysql-connector versions.
"""

import mysql.connector
from mysql.connector import errorcode

def test_connection():
    try:
        print("Testing MySQL connection with caching_sha2_password...")
        
        # For newer versions of mysql-connector, use auth_plugin parameter differently
        conn = mysql.connector.connect(
            host='localhost',
            user='ucode',
            password='Password.1',
            database='code321',
            auth_plugin='caching_sha2_password'  # This should work in newer versions
        )
        
        print("✅ Connection successful!")
        
        # Test basic query
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print(f"MySQL Version: {version[0]}")
        
        cursor.close()
        conn.close()
        return True
        
    except mysql.connector.Error as err:
        print(f"❌ MySQL Error: {err}")
        
        # Try alternative connection methods
        print("Trying alternative connection methods...")
        
        # Method 2: Try without explicit auth_plugin
        try:
            conn = mysql.connector.connect(
                host='localhost',
                user='ucode',
                password='ucode555',
                database='code321'
            )
            print("✅ Connection successful without explicit auth_plugin!")
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Alternative method failed: {e}")
        
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == '__main__':
    test_connection()
