import csv
import random
from datetime import datetime, timedelta
import os

def generate_data():
    print("Starting synthetic data generation...")
    
    # Configuration
    num_customers = 800
    num_transactions = 12000
    start_date = datetime(2025, 6, 1)
    end_date = datetime(2026, 6, 1)
    date_range_days = (end_date - start_date).days

    # Products dictionary: {StockCode: (Description, Category, UnitCost, UnitPrice)}
    products = {
        "85123A": ("White Hanging Heart T-Light Holder", "Home Decor", 1.25, 2.95),
        "71053": ("White Metal Lantern", "Home Decor", 1.80, 3.39),
        "84406B": ("Cream Cupid Hearts Coat Hanger", "Home Decor", 2.10, 4.25),
        "84029G": ("Knitted Union Flag Hot Water Bottle", "Home Decor", 2.50, 5.25),
        "84029E": ("Red Woolly Hottie White Heart", "Home Decor", 2.50, 5.25),
        "22752": ("Set 7 Babushka Nesting Boxes", "Toys & Games", 4.50, 8.50),
        "21730": ("Glass Star Frost T-Light Holder", "Home Decor", 1.65, 3.75),
        "22633": ("Hand Warmer Red Retrospot", "Apparel", 0.75, 1.85),
        "22632": ("Hand Warmer Union Jack", "Apparel", 0.75, 1.85),
        "84879": ("Assorted Colour Bird Ornament", "Home Decor", 0.85, 1.69),
        "22745": ("Poppy's Playhouse Bedroom", "Toys & Games", 1.10, 2.10),
        "22748": ("Poppy's Playhouse Kitchen", "Toys & Games", 1.10, 2.10),
        "22310": ("IVORY GIANT GARDEN THERMOMETER", "Home Decor", 3.20, 5.95),
        "84969": ("Box of 6 Assorted Colour Teaspoons", "Kitchenware", 1.85, 4.25),
        "20961": ("Strawberries Toy Box", "Toys & Games", 5.50, 12.50),
        "22960": ("Jam Making Set With Jars", "Kitchenware", 4.25, 9.95),
        "22913": ("Red Retrospot Butter Dish", "Kitchenware", 2.10, 4.95),
        "22941": ("Lace Design Cup And Saucer", "Kitchenware", 1.50, 3.75),
        "22386": ("Jumbo Bag Pink Polkadot", "Office Supplies", 0.95, 2.25),
        "85099B": ("Jumbo Bag Red Retrospot", "Office Supplies", 0.95, 2.25),
        "22382": ("Lunch Bag Woodland", "Office Supplies", 1.15, 2.55),
        "20725": ("Lunch Bag Red Retrospot", "Office Supplies", 1.15, 2.55),
        "22384": ("Lunch Bag Pink Polkadot", "Office Supplies", 1.15, 2.55),
        "22469": ("Heart Of Wicker Small", "Home Decor", 0.85, 1.95),
        "22470": ("Heart Of Wicker Large", "Home Decor", 1.80, 3.95),
        "22224": ("Wireless Mouse", "Electronics", 6.50, 15.99),
        "22225": ("Bluetooth Speaker Mini", "Electronics", 12.00, 24.99),
        "22226": ("USB-C Fast Charging Cable", "Electronics", 2.10, 7.99),
        "22227": ("Noise Cancelling Headphones", "Electronics", 35.00, 79.99),
        "21034": ("Classic Denim Jacket", "Apparel", 18.00, 45.00),
        "21035": ("Vintage Cotton T-Shirt", "Apparel", 5.00, 12.50),
        "21036": ("Cozy Fleece Hoodie", "Apparel", 14.50, 34.99),
        "23199": ("Wooden Board Game Set", "Toys & Games", 6.20, 14.95),
        "23200": ("3D Wooden Space Puzzle", "Toys & Games", 3.10, 7.50),
        "23201": ("Luxury Playing Cards", "Toys & Games", 1.25, 3.99),
        "23206": ("Ceramic Plate Set (4pcs)", "Kitchenware", 8.50, 19.95),
        "23207": ("Stainless Steel Chef Knife", "Kitchenware", 11.20, 27.50),
        "23208": ("Bamboo Cutting Board", "Kitchenware", 3.80, 9.99)
    }

    stock_codes = list(products.keys())

    # Countries list with probabilities
    countries = ["United Kingdom", "Germany", "France", "EIRE", "Spain", "Netherlands", "Belgium", "Australia"]
    country_weights = [0.82, 0.05, 0.04, 0.03, 0.02, 0.015, 0.015, 0.01]

    # Generate customer lookup
    customer_ids = [10000 + i for i in range(num_customers)]
    customer_profiles = {}
    for cid in customer_ids:
        # Assign a base weight of purchasing frequency (power law distribution)
        freq_weight = random.choices([1, 3, 10, 30], weights=[0.50, 0.30, 0.15, 0.05])[0]
        # Assign country to each customer
        country = random.choices(countries, weights=country_weights)[0]
        customer_profiles[cid] = {"weight": freq_weight, "country": country}

    # Generate transactions
    transactions = []
    current_invoice_num = 536365
    
    # We want to group items into transactions (Invoices)
    # Average items per invoice: 4-10
    invoice_date = start_date
    
    # Generate list of invoice headers
    invoice_list = []
    temp_date = start_date
    while temp_date < end_date:
        # Number of invoices per day: random between 10 and 40
        daily_invoices = random.randint(10, 40)
        for _ in range(daily_invoices):
            # Select customer
            cid = random.choices(customer_ids, weights=[customer_profiles[c]["weight"] for c in customer_ids])[0]
            # Precise invoice timestamp
            hour = random.randint(8, 18)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            inv_time = temp_date.replace(hour=hour, minute=minute, second=second)
            
            # Is this transaction a cancellation? (approx 2.5% rate)
            is_canceled = random.random() < 0.025
            
            invoice_list.append({
                "invoice_num": current_invoice_num,
                "customer_id": cid,
                "date": inv_time,
                "is_canceled": is_canceled,
                "country": customer_profiles[cid]["country"]
            })
            current_invoice_num += 1
            
        temp_date += timedelta(days=1)

    # Now generate transaction lines
    lines = []
    for inv in invoice_list:
        # Number of items in this invoice
        num_items = random.randint(1, 15)
        
        # If it is canceled, we will mimic a subset of items returned
        # Or cancel the entire order
        invoice_prefix = f"C{inv['invoice_num']}" if inv["is_canceled"] else str(inv["invoice_num"])
        
        selected_stocks = random.sample(stock_codes, k=min(num_items, len(stock_codes)))
        
        for stock_code in selected_stocks:
            desc, cat, cost, price = products[stock_code]
            
            # Quantity purchased
            if inv["is_canceled"]:
                qty = -random.randint(1, 5) # Negative for cancellation
            else:
                # Normal purchase distribution: mostly small quantities, occasional bulk
                qty = random.choices([1, 2, 4, 6, 12, 24, 48, 100], weights=[0.4, 0.3, 0.15, 0.08, 0.04, 0.02, 0.007, 0.003])[0]
            
            # UnitPrice could have a tiny discount or variance occasionally
            price_var = price
            if random.random() < 0.1: # 10% chance of small discount
                price_var = round(price * random.uniform(0.9, 0.95), 2)

            lines.append({
                "InvoiceNo": invoice_prefix,
                "StockCode": stock_code,
                "Description": desc,
                "Category": cat,
                "Quantity": qty,
                "InvoiceDate": inv["date"].strftime("%Y-%m-%d %H:%M:%S"),
                "UnitPrice": price_var,
                "UnitCost": cost,
                "CustomerID": inv["customer_id"],
                "Country": inv["country"]
            })

    # Ensure directories exist and save
    os.makedirs("c:/Users/Sharukh/Data Analytics classes/E-Commerce Analytics Dashboard/data", exist_ok=True)
    csv_path = "c:/Users/Sharukh/Data Analytics classes/E-Commerce Analytics Dashboard/data/transactions_raw.csv"
    
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["InvoiceNo", "StockCode", "Description", "Category", "Quantity", "InvoiceDate", "UnitPrice", "UnitCost", "CustomerID", "Country"])
        writer.writeheader()
        writer.writerows(lines)
        
    print(f"Dataset generated successfully! Created {len(lines)} records.")
    print(f"File saved to: {csv_path}")

if __name__ == "__main__":
    generate_data()
