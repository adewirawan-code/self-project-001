#!/usr/bin/env python3
"""
Test PyMySQL connection.
"""

import pymysql
from pymysql import Error

def test_pymysql_connection():
    try:
        print("Testing PyMySQL connection...")
        
        connection = pymysql.connect(
            host='localhost',
            user='ucode',
            password='Password.1',
            database='code321',
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        
        print("✅ PyMySQL connection successful!")
        
        # Test a simple query
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            result = cursor.fetchone()
            print(f"MySQL Version: {result['VERSION()']}")
            
            # Check users table
            cursor.execute("SELECT COUNT(*) as user_count FROM tUser")
            count_result = cursor.fetchone()
            print(f"Users in database: {count_result['user_count']}")
        
        connection.close()
        return True
        
    except Error as e:
        print(f"❌ PyMySQL connection failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == '__main__':
    test_pymysql_connection()
