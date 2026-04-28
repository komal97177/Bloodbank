import mysql.connector

def setup_database():
    """Initialize the database and create all tables"""
    try:
        # Connect to MySQL server (without database)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',  # Your MySQL username
            password='IGDTUW@1000'  # Your MySQL password
        )
        
        cursor = connection.cursor()
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS blood_bank")
        print("✅ Database 'blood_bank' created or already exists")
        
        # Use the database
        cursor.execute("USE blood_bank")
        
        # Create donor table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS donor (
                donor_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                age INT CHECK (age >= 16 AND age <= 80),
                blood_group VARCHAR(5),
                contact VARCHAR(15)
            )
        """)
        print("✅ Table 'donor' created")
        
        # Create blood_stock table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blood_stock (
                stock_id INT PRIMARY KEY AUTO_INCREMENT,
                blood_group VARCHAR(5) UNIQUE,
                quantity INT DEFAULT 0
            )
        """)
        print("✅ Table 'blood_stock' created")
        
        # Create donation table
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
        print("✅ Table 'donation' created")
        
        # Create hospital table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS hospital (
                hospital_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100),
                location VARCHAR(100),
                contact VARCHAR(15)
            )
        """)
        print("✅ Table 'hospital' created")
        
        # Create request table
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
        print("✅ Table 'request' created")
        
        # Insert sample data
        cursor.execute("SELECT COUNT(*) FROM hospital")
        hospital_count = cursor.fetchone()[0]
        
        if hospital_count == 0:
            cursor.execute("""
                INSERT INTO hospital (name, location, contact) VALUES
                ('City General Hospital', 'Downtown', '011-23456789'),
                ('Memorial Medical Center', 'North District', '011-98765432'),
                ('St. Mary\'s Hospital', 'South Extension', '011-45678901')
            """)
            print("✅ Sample hospital data added")
        
        # Insert initial blood stock with zero quantities
        blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
        for bg in blood_groups:
            cursor.execute("""
                INSERT IGNORE INTO blood_stock (blood_group, quantity) VALUES (%s, 0)
            """, (bg,))
        print("✅ Initial blood stock records created")
        
        connection.commit()
        print("\n🎉 Database setup completed successfully!")
        
    except Exception as e:
        print(f"❌ Error setting up database: {e}")
    
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    setup_database()