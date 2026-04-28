from db_config import DatabaseConnection

def test_blood_stock():
    print("🧪 Testing Blood Stock Module")
    print("-" * 40)
    
    db = DatabaseConnection()
    
    # Test 1: Check if table exists and has correct columns
    print("\n1. Checking blood_stock table structure...")
    columns = db.fetch_all("DESCRIBE blood_stock")
    if columns:
        for col in columns:
            print(f"   Column: {col[0]}, Type: {col[1]}")
    else:
        print("   ❌ Table structure check failed")
        return
    
    # Test 2: Get blood stock
    print("\n2. Fetching blood stock data...")
    stock = db.fetch_all("SELECT blood_group, quantity FROM blood_stock ORDER BY blood_group")
    
    if stock:
        print("   ✅ Blood stock data retrieved successfully:")
        total = 0
        for bg, qty in stock:
            print(f"      {bg}: {qty} units")
            total += qty
        print(f"\n   📊 Total blood units: {total}")
    else:
        print("   ⚠️ No blood stock data found")
    
    # Test 3: Update stock
    print("\n3. Testing stock update...")
    result = db.execute_query("UPDATE blood_stock SET quantity = quantity + 5 WHERE blood_group = 'O+'")
    if result:
        print("   ✅ Stock update successful")
        
        # Verify update
        new_qty = db.fetch_one("SELECT quantity FROM blood_stock WHERE blood_group = 'O+'")
        if new_qty:
            print(f"   📊 O+ blood group now has {new_qty[0]} units")
    else:
        print("   ❌ Stock update failed")
    
    db.close()
    
    print("\n" + "="*40)
    print("✅ Tests completed!")

if __name__ == "__main__":
    test_blood_stock()