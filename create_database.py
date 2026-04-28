import mysql.connector
from mysql.connector import Error

# Your correct credentials
config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'IGDTUW@1000'  # ← Put YOUR actual password here
}

try:
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    
    # Create database
    cursor.execute("CREATE DATABASE IF NOT EXISTS blood_bank")
    print("✅ Database 'blood_bank' created successfully!")
    
    # Show all databases to verify
    cursor.execute("SHOW DATABASES")
    databases = cursor.fetchall()
    print("\n📚 Available databases:")
    for db in databases:
        print(f"   - {db[0]}")
    
except Error as e:
    print(f"❌ Error: {e}")
    
finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("\n🔒 Connection closed")