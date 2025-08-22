from mysql import connector

try:
    connection = connector.connect(
        host='localhost',
        user='ucode',
        password='Password.1',
        database='code321'
    )
    print("✅ Connection successful!")
    connection.close()
except connector.Error as err:
    print(f"❌ Connection failed: {err}")