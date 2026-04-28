import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

class DatabaseConnection:
    def __init__(self):
        self.connection = None
        self.connect()
    
    
    def connect(self):
        """Establish connection to MySQL database"""
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            if self.connection.is_connected():
                print("✅ Successfully connected to Blood Bank Database")
                print(f"   Server version: {self.connection.get_server_info()}")
        except Error as e:
            print(f"❌ Connection error: {e}")
            print("\n💡 Troubleshooting:")
            print("   1. Check your password in config.py")
            print("   2. Make sure MySQL is running")
            print("   3. For XAMPP, password should be empty string: ''")
            self.connection = None
    
    def get_cursor(self):
        """Return a cursor for database operations"""
        if self.connection:
            return self.connection.cursor()
        return None
    
    def execute_query(self, query, params=None):
        """Execute a query with parameters"""
        if not self.connection:
            print("❌ No database connection")
            return None
            
        cursor = self.get_cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return cursor
        except Error as e:
            print(f"❌ Query error: {e}")
            if self.connection:
                self.connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
    
    def fetch_all(self, query, params=None):
        """Fetch all results from a query"""
        if not self.connection:
            print("❌ No database connection")
            return []
            
        cursor = self.get_cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            results = cursor.fetchall()
            return results
        except Error as e:
            print(f"❌ Fetch error: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def fetch_one(self, query, params=None):
        """Fetch single result from a query"""
        if not self.connection:
            print("❌ No database connection")
            return None
            
        cursor = self.get_cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"❌ Fetch error: {e}")
            return None
        finally:
            if cursor:
                cursor.close()

                
    
    def close(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("🔒 Database connection closed")

            # config.py
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'IGDTUW@1000',  # ← PUT YOUR PASSWORD
    'database': 'blood_bank'
}