from db_config import DatabaseConnection

def verify_system():
    print("🔍 Verifying Blood Bank System Setup...")
    print("-" * 40)
    
    db = DatabaseConnection()
    
    # Check tables
    tables = ['donor', 'blood_stock', 'donation', 'hospital', 'request']
    
    for table in tables:
        try:
            result = db.fetch_one(f"SELECT COUNT(*) FROM {table}")
            if result:
                count = result[0]
                print(f"✅ Table '{table}': {count} records")
            else:
                print(f"❌ Table '{table}' exists but query failed")
        except Exception as e:
            print(f"❌ Table '{table}': Error - {e}")
    
    # Show blood stock summary
    print("\n📊 Blood Stock Summary:")
    stock = db.fetch_all("SELECT blood_group, quantity FROM blood_stock WHERE quantity > 0 ORDER BY blood_group")
    
    if stock:
        for bg, qty in stock:
            print(f"   {bg}: {qty} units")
    else:
        print("   No blood stock available yet")
    
    db.close()

if __name__ == "__main__":
    verify_system()