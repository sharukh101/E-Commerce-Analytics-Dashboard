import sqlite3
import csv
import os
from datetime import datetime

def run_analytics():
    db_path = "c:/Users/Sharukh/Data Analytics classes/E-Commerce Analytics Dashboard/data/ecommerce.db"
    clean_dir = "c:/Users/Sharukh/Data Analytics classes/E-Commerce Analytics Dashboard/clean_data"
    os.makedirs(clean_dir, exist_ok=True)

    print(f"Connecting to database {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # --------------------------------------------------------------------
    # TASK 1: CUSTOMER SEGMENTATION (RFM ANALYSIS)
    # --------------------------------------------------------------------
    print("Performing RFM Customer Segmentation...")
    
    # Get raw RFM metrics per customer
    # Reference Date: 2026-06-02 (1 day after dataset ends)
    cursor.execute("""
        SELECT 
            CustomerID,
            Country,
            MIN(julianday('2026-06-02') - julianday(InvoiceDate)) as recency,
            COUNT(DISTINCT CASE WHEN Quantity > 0 THEN InvoiceNo END) as frequency,
            SUM(Quantity * UnitPrice) as monetary
        FROM transactions
        GROUP BY CustomerID, Country;
    """)
    customers = cursor.fetchall()
    
    # Parse into structures to calculate quantiles
    # customers list items: (CustomerID, Country, Recency, Frequency, Monetary)
    cust_data = []
    recencies = []
    frequencies = []
    monetaries = []
    
    for row in customers:
        if row[0] is None:
            continue
        c_id = row[0]
        country = row[1]
        rec = float(row[2])
        freq = int(row[3])
        mon = float(row[4])
        
        cust_data.append({
            "CustomerID": c_id,
            "Country": country,
            "Recency": rec,
            "Frequency": freq,
            "Monetary": mon
        })
        recencies.append(rec)
        frequencies.append(freq)
        monetaries.append(mon)

    # Sort values to calculate quintiles (20%, 40%, 60%, 80% boundaries)
    recencies_sorted = sorted(recencies)
    frequencies_sorted = sorted(frequencies)
    monetaries_sorted = sorted(monetaries)
    
    n = len(cust_data)
    
    def get_quintile_score(val, sorted_list, ascending=True):
        # Find percentile rank of val in sorted_list
        # Since frequency has many duplicate low values (e.g. 1 order),
        # we handle duplicates gracefully by using simple rank thresholds.
        rank = sorted_list.index(val)
        percentile = rank / len(sorted_list)
        
        if ascending:
            # For Recency: lower is better (newer purchase -> lower recency value -> higher score)
            if percentile < 0.2: return 5
            elif percentile < 0.4: return 4
            elif percentile < 0.6: return 3
            elif percentile < 0.8: return 2
            else: return 1
        else:
            # For Frequency & Monetary: higher is better
            if percentile < 0.2: return 1
            elif percentile < 0.4: return 2
            elif percentile < 0.6: return 3
            elif percentile < 0.8: return 4
            else: return 5

    # Assign scores and segment names
    rfm_rows = []
    for c in cust_data:
        r_score = get_quintile_score(c["Recency"], recencies_sorted, ascending=True)
        f_score = get_quintile_score(c["Frequency"], frequencies_sorted, ascending=False)
        m_score = get_quintile_score(c["Monetary"], monetaries_sorted, ascending=False)
        
        # Segment logic
        # Cascading rules based on R & F scores
        if r_score in [4, 5] and f_score in [4, 5]:
            segment = "Champions"
        elif r_score in [3, 4, 5] and f_score in [3, 4, 5]:
            segment = "Loyal Customers"
        elif r_score in [3, 4, 5] and f_score in [2, 3]:
            segment = "Potential Loyalists"
        elif r_score in [4, 5] and f_score == 1:
            segment = "New Customers"
        elif r_score == 3 and f_score == 1:
            segment = "Promising"
        elif r_score == 3 and f_score == 2:
            segment = "Need Attention"
        elif r_score == 2 and f_score in [1, 2]:
            segment = "About to Sleep"
        elif r_score in [1, 2] and f_score in [4, 5]:
            segment = "Can't Lose Them / At Risk"
        elif r_score in [1, 2] and f_score == 3:
            segment = "At Risk"
        elif r_score == 1 and f_score in [1, 2]:
            segment = "Lost Customers"
        else:
            segment = "Hibernating"

        rfm_rows.append({
            "CustomerID": c["CustomerID"],
            "Country": c["Country"],
            "Recency": round(c["Recency"], 1),
            "Frequency": c["Frequency"],
            "Monetary": round(c["Monetary"], 2),
            "R_Score": r_score,
            "F_Score": f_score,
            "M_Score": m_score,
            "RFM_Score": int(f"{r_score}{f_score}{m_score}"),
            "Segment": segment
        })

    # Write RFM Customer segments CSV
    rfm_csv_path = os.path.join(clean_dir, "customer_segmentation.csv")
    with open(rfm_csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["CustomerID", "Country", "Recency", "Frequency", "Monetary", "R_Score", "F_Score", "M_Score", "RFM_Score", "Segment"])
        writer.writeheader()
        writer.writerows(rfm_rows)
    print(f"Customer segmentation saved to {rfm_csv_path}")


    # --------------------------------------------------------------------
    # TASK 2: MONTHLY REVENUE & PROFITABILITY TRENDS
    # --------------------------------------------------------------------
    print("Calculating Monthly Revenue & Profitability Trends...")
    cursor.execute("""
        SELECT 
            strftime('%Y-%m', InvoiceDate) as Year_Month,
            ROUND(SUM(Quantity * UnitPrice), 2) as Revenue,
            ROUND(SUM(Quantity * UnitCost), 2) as Cost,
            ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Profit,
            COUNT(DISTINCT InvoiceNo) as Orders,
            COUNT(DISTINCT CustomerID) as Active_Customers
        FROM transactions
        GROUP BY Year_Month
        ORDER BY Year_Month;
    """)
    monthly_trends = cursor.fetchall()
    
    monthly_csv_path = os.path.join(clean_dir, "monthly_revenue_trends.csv")
    with open(monthly_csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Year_Month", "Revenue", "Cost", "Profit", "Orders", "Active_Customers", "Profit_Margin_Pct"])
        for row in monthly_trends:
            rev = row[1]
            profit = row[3]
            margin_pct = round((profit / rev) * 100, 2) if rev != 0 else 0.0
            writer.writerow(list(row) + [margin_pct])
    print(f"Monthly trends saved to {monthly_csv_path}")


    # --------------------------------------------------------------------
    # TASK 3: PRODUCT PERFORMANCE & PROFIT MARGINS
    # --------------------------------------------------------------------
    print("Calculating Product Performance & Margins...")
    cursor.execute("""
        SELECT 
            StockCode,
            Description,
            Category,
            SUM(Quantity) as Quantity_Sold,
            ROUND(SUM(Quantity * UnitPrice), 2) as Revenue,
            ROUND(SUM(Quantity * UnitCost), 2) as Cost,
            ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Profit
        FROM transactions
        GROUP BY StockCode, Description, Category
        ORDER BY Quantity_Sold DESC;
    """)
    product_performance = cursor.fetchall()
    
    product_csv_path = os.path.join(clean_dir, "product_performance.csv")
    with open(product_csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["StockCode", "Description", "Category", "Quantity_Sold", "Revenue", "Cost", "Profit", "Profit_Margin_Pct"])
        for row in product_performance:
            rev = row[4]
            profit = row[6]
            margin_pct = round((profit / rev) * 100, 2) if rev != 0 else 0.0
            writer.writerow(list(row) + [margin_pct])
    print(f"Product performance saved to {product_csv_path}")


    # --------------------------------------------------------------------
    # TASK 4: COUNTRY-LEVEL AGGREGATIONS
    # --------------------------------------------------------------------
    print("Calculating Country-level Performance...")
    cursor.execute("""
        SELECT 
            Country,
            ROUND(SUM(Quantity * UnitPrice), 2) as Revenue,
            ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Profit,
            COUNT(DISTINCT InvoiceNo) as Orders
        FROM transactions
        GROUP BY Country
        ORDER BY Revenue DESC;
    """)
    country_perf = cursor.fetchall()
    
    country_csv_path = os.path.join(clean_dir, "country_performance.csv")
    with open(country_csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Country", "Revenue", "Profit", "Orders", "Profit_Margin_Pct"])
        for row in country_perf:
            rev = row[1]
            profit = row[2]
            margin_pct = round((profit / rev) * 100, 2) if rev != 0 else 0.0
            writer.writerow(list(row) + [margin_pct])
    print(f"Country performance saved to {country_csv_path}")

    # Close connection
    conn.close()
    print("Data analytics processing complete! All outputs generated.")

if __name__ == "__main__":
    run_analytics()
