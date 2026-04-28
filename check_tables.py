from db_config import DatabaseConnection

db = DatabaseConnection()

# Check blood_stock table structure
print("📋 Blood Stock Table Structure:")
result = db.fetch_all("DESCRIBE blood_stock")
if result:
    for col in result:
        print(f"   {col}")
else:
    print("   Table not found or empty")

# Check all tables
print("\n📋 All Tables:")
tables = db.fetch_all("SHOW TABLES")
for table in tables:
    print(f"   - {table[0]}")

db.close()