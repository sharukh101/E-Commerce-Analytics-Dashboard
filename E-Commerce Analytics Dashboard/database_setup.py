import sqlite3
import csv
import os

def setup_database():
    db_dir = "c:/Users/Sharukh/Data Analytics classes/E-Commerce Analytics Dashboard/data"
    os.makedirs(db_dir, exist_ok=True)
    db_path = os.path.join(db_dir, "ecommerce.db")
    csv_path = os.path.join(db_dir, "transactions_raw.csv")

    print(f"Connecting to database at {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Drop existing table if it exists
    cursor.execute("DROP TABLE IF EXISTS transactions;")

    # Create transactions table schema
    print("Creating 'transactions' table...")
    cursor.execute("""
    CREATE TABLE transactions (
        InvoiceNo TEXT,
        StockCode TEXT,
        Description TEXT,
        Category TEXT,
        Quantity INTEGER,
        InvoiceDate TEXT,
        UnitPrice REAL,
        UnitCost REAL,
        CustomerID INTEGER,
        Country TEXT
    );
    """)

    # Open CSV file and parse data
    print("Reading and loading transactions data from CSV...")
    with open(csv_path, mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader) # Skip header row
        
        # Batch insert for speed
        batch_size = 5000
        batch = []
        
        for row in reader:
            # Type conversions
            # row format: [InvoiceNo, StockCode, Description, Category, Quantity, InvoiceDate, UnitPrice, UnitCost, CustomerID, Country]
            qty = int(row[4])
            u_price = float(row[6])
            u_cost = float(row[7])
            cust_id = int(row[8])
            
            batch.append((
                row[0], # InvoiceNo
                row[1], # StockCode
                row[2], # Description
                row[3], # Category
                qty,    # Quantity
                row[5], # InvoiceDate (stored as ISO-8601 string)
                u_price,# UnitPrice
                u_cost, # UnitCost
                cust_id,# CustomerID
                row[9]  # Country
            ))
            
            if len(batch) >= batch_size:
                cursor.executemany("""
                INSERT INTO transactions (InvoiceNo, StockCode, Description, Category, Quantity, InvoiceDate, UnitPrice, UnitCost, CustomerID, Country)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """, batch)
                batch = []
                
        # Insert any remaining records
        if batch:
            cursor.executemany("""
            INSERT INTO transactions (InvoiceNo, StockCode, Description, Category, Quantity, InvoiceDate, UnitPrice, UnitCost, CustomerID, Country)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """, batch)

    # Creating database indexes for performance in SQL and BI tools
    print("Creating indexes on 'transactions' table...")
    cursor.execute("CREATE INDEX idx_invoice_no ON transactions(InvoiceNo);")
    cursor.execute("CREATE INDEX idx_customer_id ON transactions(CustomerID);")
    cursor.execute("CREATE INDEX idx_stock_code ON transactions(StockCode);")
    cursor.execute("CREATE INDEX idx_invoice_date ON transactions(InvoiceDate);")

    # Commit and verify counts
    conn.commit()
    
    cursor.execute("SELECT COUNT(*) FROM transactions;")
    row_count = cursor.fetchone()[0]
    print(f"Database setup complete! Loaded {row_count} rows into the 'transactions' table.")
    
    # Close connection
    conn.close()

if __name__ == "__main__":
    setup_database()
