import mysql.connector
from mysql.connector import Error

# YOUR CREDENTIALS - UPDATE THESE
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'IGDTUW@1000'  # ← PUT YOUR PASSWORD HERE
}

def fix_database():
    connection = None
    cursor = None
    
    try:
        print("🔧 Fixing database schema...")
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Select database
        cursor.execute("USE blood_bank")
        
        # Drop and recreate blood_stock table with correct schema
        print("\n1. Recreating blood_stock table...")
        cursor.execute("DROP TABLE IF EXISTS blood_stock")
        cursor.execute("""
            CREATE TABLE blood_stock (
                stock_id INT PRIMARY KEY AUTO_INCREMENT,
                blood_group VARCHAR(5) UNIQUE NOT NULL,
                quantity INT DEFAULT 0
            )
        """)
        print("   ✅ blood_stock table recreated")
        
        # Initialize blood groups
        blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
        for bg in blood_groups:
            cursor.execute("""
                INSERT INTO blood_stock (blood_group, quantity) VALUES (%s, 0)
            """, (bg,))
        print("   ✅ Blood groups initialized")
        
        # Check and fix other tables
        print("\n2. Verifying other tables...")
        
        # Donor table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS donor (
                donor_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                age INT,
                blood_group VARCHAR(5),
                contact VARCHAR(15)
            )
        """)
        print("   ✅ donor table verified")
        
        # Donation table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS donation (
                donation_id INT PRIMARY KEY AUTO_INCREMENT,
                donor_id INT,
                blood_group VARCHAR(5),
                donation_date DATE,
                quantity INT DEFAULT 1,
                FOREIGN KEY (donor_id) REFERENCES donor(donor_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ donation table verified")
        
        # Hospital table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS hospital (
                hospital_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100),
                location VARCHAR(100),
                contact VARCHAR(15)
            )
        """)
        print("   ✅ hospital table verified")
        
        # Check if hospitals exist
        cursor.execute("SELECT COUNT(*) FROM hospital")
        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                INSERT INTO hospital (name, location, contact) VALUES
                ('City General Hospital', 'Downtown', '011-23456789'),
                ('Memorial Medical Center', 'North District', '011-98765432'),
                ('St. Mary\'s Hospital', 'South Extension', '011-45678901')
            """)
            print("   ✅ Sample hospitals added")
        
        # Request table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS request (
                request_id INT PRIMARY KEY AUTO_INCREMENT,
                hospital_id INT,
                blood_group VARCHAR(5),
                quantity INT,
                status ENUM('Pending', 'Approved', 'Completed') DEFAULT 'Pending',
                request_date DATE,
                FOREIGN KEY (hospital_id) REFERENCES hospital(hospital_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ request table verified")
        
        # Add sample donor if none exists
        cursor.execute("SELECT COUNT(*) FROM donor")
        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                INSERT INTO donor (name, age, blood_group, contact) VALUES
                ('Rahul Sharma', 28, 'O+', '9876543210'),
                ('Priya Patel', 32, 'A+', '9876543211'),
                ('Amit Kumar', 25, 'B+', '9876543212'),
                ('Neha Singh', 30, 'AB+', '9876543213'),
                ('Vikram Verma', 35, 'O-', '9876543214')
            """)
            print("   ✅ Sample donors added")
            
            # Update blood stock based on sample donors
            cursor.execute("""
                UPDATE blood_stock SET quantity = quantity + 1 
                WHERE blood_group IN ('O+', 'A+', 'B+', 'AB+', 'O-')
            """)
            print("   ✅ Blood stock updated with sample data")
        
        connection.commit()
        
        # Show final stock
        print("\n📊 Current Blood Stock:")
        cursor.execute("SELECT blood_group, quantity FROM blood_stock ORDER BY blood_group")
        stock = cursor.fetchall()
        for bg, qty in stock:
            status = "🟢" if qty > 0 else "🔴"
            print(f"   {status} {bg}: {qty} units")
        
        print("\n" + "="*50)
        print("✅ DATABASE FIXED SUCCESSFULLY!")
        print("="*50)
        
    except Error as e:
        print(f"\n❌ Error: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            print("\n🔒 Database connection closed")

if __name__ == "__main__":
    print("="*50)
    print("DATABASE REPAIR TOOL")
    print("="*50)
    confirm = input("\n⚠️  This will reset the blood_stock table. Continue? (y/n): ")
    if confirm.lower() == 'y':
        fix_database()
    else:
        print("Operation cancelled")