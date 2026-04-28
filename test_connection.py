from config import DB_CONFIG
import mysql.connector

print("Testing database connection...")
print(f"Host: {DB_CONFIG['host']}")
print(f"User: {DB_CONFIG['user']}")
print(f"Password: {'*' * len(DB_CONFIG['password'])}")
print(f"Database: {DB_CONFIG['database']}")
print()

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    print("✅ CONNECTION SUCCESSFUL!")
    print(f"MySQL Version: {conn.get_server_info()}")
    conn.close()
except Exception as e:
    print(f"❌ CONNECTION FAILED: {e}")
    print("\n💡 FIX THIS:")
    print("1. Open config.py")
    print("2. Update the password field")
    print("3. If using XAMPP, set password = ''")
    print("4. Make sure MySQL is running")