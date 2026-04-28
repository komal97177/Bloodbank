import mysql.connector
from config import DB_CONFIG

def update_blood_stock():
    """Update blood stock based on existing donors and donations"""
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("🩸 Updating Blood Stock...")
        print("-" * 40)
        
        # First, reset all blood stock to zero
        cursor.execute("UPDATE blood_stock SET quantity = 0")
        print("✅ Reset all blood stock to 0")
        
        # Count donors by blood group
        cursor.execute("""
            SELECT blood_group, COUNT(*) as donor_count 
            FROM donor 
            WHERE blood_group IS NOT NULL 
            GROUP BY blood_group
        """)
        
        donor_counts = cursor.fetchall()
        
        print("\n📊 Donors by Blood Group:")
        print("-" * 40)
        
        total_donors = 0
        for blood_group, count in donor_counts:
            # Update blood stock
            cursor.execute("""
                UPDATE blood_stock 
                SET quantity = %s 
                WHERE blood_group = %s
            """, (count, blood_group))
            
            print(f"   {blood_group}: {count} donor(s)")
            total_donors += count
        
        # Also check donations table
        cursor.execute("""
            SELECT blood_group, SUM(quantity) as total_units 
            FROM donation 
            WHERE blood_group IS NOT NULL 
            GROUP BY blood_group
        """)
        
        donation_counts = cursor.fetchall()
        
        print("\n📊 Blood Units from Donations:")
        print("-" * 40)
        for blood_group, units in donation_counts:
            print(f"   {blood_group}: {units} unit(s)")
        
        conn.commit()
        
        # Show final blood stock
        print("\n📊 FINAL BLOOD STOCK:")
        print("-" * 40)
        cursor.execute("SELECT blood_group, quantity FROM blood_stock ORDER BY blood_group")
        stock = cursor.fetchall()
        
        for blood_group, quantity in stock:
            status = "🟢" if quantity > 0 else "🔴"
            bar = "█" * min(quantity, 20) if quantity > 0 else "░"
            print(f"   {status} {blood_group}: {quantity:3} units {bar}")
        
        print("\n" + "="*40)
        print(f"✅ Total Donors: {total_donors}")
        print(f"✅ Blood Stock Updated Successfully!")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")

def add_sample_donors():
    """Add sample donors if none exist"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check if donors exist
        cursor.execute("SELECT COUNT(*) FROM donor")
        count = cursor.fetchone()[0]
        
        if count == 0:
            print("\n📝 Adding sample donors...")
            
            sample_donors = [
                ("Rahul Sharma", 28, "O+", "9876543210"),
                ("Priya Patel", 32, "A+", "9876543211"),
                ("Amit Kumar", 25, "B+", "9876543212"),
                ("Neha Singh", 30, "AB+", "9876543213"),
                ("Vikram Verma", 35, "O-", "9876543214"),
                ("Sneha Reddy", 27, "A-", "9876543215"),
                ("Rajesh Khanna", 40, "B-", "9876543216"),
                ("Anita Desai", 29, "AB-", "9876543217"),
                ("Sunil Gavaskar", 45, "O+", "9876543218"),
                ("Kiran Bedi", 38, "A+", "9876543219"),
            ]
            
            for donor in sample_donors:
                cursor.execute("""
                    INSERT INTO donor (name, age, blood_group, contact) 
                    VALUES (%s, %s, %s, %s)
                """, donor)
                
                # Also add to donation table
                cursor.execute("""
                    INSERT INTO donation (donor_id, blood_group, donation_date, quantity)
                    VALUES (LAST_INSERT_ID(), %s, CURDATE(), 1)
                """, (donor[2],))
            
            conn.commit()
            print(f"✅ Added {len(sample_donors)} sample donors")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error adding sample donors: {e}")

if __name__ == "__main__":
    print("="*50)
    print("🩸 BLOOD BANK STOCK FIX UTILITY")
    print("="*50)
    
    # Add sample donors if needed
    add_sample_donors()
    
    # Update blood stock
    update_blood_stock()
    
    print("\n✅ Done! Run 'python blood_bank_app.py' to see the updated stock.")