-- ====================================================================
-- E-COMMERCE ANALYTICS SQL QUERIES
-- Database: SQLite (ecommerce.db)
-- Designed for importing directly into Power BI, Tableau, or SQLite DB
-- ====================================================================

-- --------------------------------------------------------------------
-- SECTION 1: SCHEMA OVERVIEW & RAW DATA INSPECTION
-- --------------------------------------------------------------------

-- Preview the first 10 rows
SELECT * FROM transactions LIMIT 10;

-- Get total transaction count and unique counts
SELECT 
    COUNT(*) as total_rows,
    COUNT(DISTINCT InvoiceNo) as total_invoices,
    COUNT(DISTINCT CustomerID) as total_customers,
    COUNT(DISTINCT StockCode) as total_distinct_products,
    COUNT(DISTINCT Country) as total_countries
FROM transactions;


-- --------------------------------------------------------------------
-- SECTION 2: REVENUE ANALYSIS
-- --------------------------------------------------------------------

-- Query 2.1: Key Performance Indicators (KPIs)
-- Note: Cancelled orders (InvoiceNo starts with 'C') have negative Quantity
SELECT 
    ROUND(SUM(Quantity * UnitPrice), 2) as Gross_Revenue,
    COUNT(DISTINCT InvoiceNo) as Total_Orders,
    COUNT(DISTINCT CustomerID) as Total_Customers,
    ROUND(SUM(Quantity * UnitPrice) / COUNT(DISTINCT InvoiceNo), 2) as Average_Order_Value_AOV
FROM transactions;

-- Query 2.2: Monthly Revenue and Order Growth Trends
SELECT 
    strftime('%Y-%m', InvoiceDate) as Year_Month,
    ROUND(SUM(Quantity * UnitPrice), 2) as Monthly_Revenue,
    COUNT(DISTINCT InvoiceNo) as Monthly_Orders,
    COUNT(DISTINCT CustomerID) as Active_Customers,
    ROUND(SUM(Quantity * UnitPrice) / COUNT(DISTINCT InvoiceNo), 2) as Monthly_AOV
FROM transactions
GROUP BY Year_Month
ORDER BY Year_Month;

-- Query 2.3: Revenue by Country
SELECT 
    Country,
    ROUND(SUM(Quantity * UnitPrice), 2) as Total_Revenue,
    COUNT(DISTINCT InvoiceNo) as Order_Count,
    ROUND(SUM(Quantity * UnitPrice) / COUNT(DISTINCT InvoiceNo), 2) as AOV
FROM transactions
GROUP BY Country
ORDER BY Total_Revenue DESC;


-- --------------------------------------------------------------------
-- SECTION 3: PRODUCT PERFORMANCE
-- --------------------------------------------------------------------

-- Query 3.1: Top 10 Best Selling Products by Quantity (Excluding Cancellations)
SELECT 
    StockCode,
    Description,
    Category,
    SUM(Quantity) as Quantity_Sold,
    ROUND(SUM(Quantity * UnitPrice), 2) as Product_Revenue
FROM transactions
WHERE Quantity > 0
GROUP BY StockCode, Description, Category
ORDER BY Quantity_Sold DESC
LIMIT 10;

-- Query 3.2: Top Categories by Revenue (Net of Cancellations)
SELECT 
    Category,
    SUM(Quantity) as Quantity_Sold,
    ROUND(SUM(Quantity * UnitPrice), 2) as Net_Revenue,
    COUNT(DISTINCT InvoiceNo) as Order_Count
FROM transactions
GROUP BY Category
ORDER BY Net_Revenue DESC;

-- Query 3.3: Product Return/Cancellation Rates
SELECT 
    StockCode,
    Description,
    Category,
    SUM(CASE WHEN Quantity < 0 THEN -Quantity ELSE 0 END) as Cancelled_Quantity,
    SUM(CASE WHEN Quantity > 0 THEN Quantity ELSE 0 END) as Purchased_Quantity,
    ROUND(CAST(SUM(CASE WHEN Quantity < 0 THEN -Quantity ELSE 0 END) AS REAL) / 
          NULLIF(SUM(CASE WHEN Quantity > 0 THEN Quantity ELSE 0 END), 0) * 100, 2) as Return_Rate_Percentage
FROM transactions
GROUP BY StockCode, Description, Category
HAVING Purchased_Quantity > 100
ORDER BY Return_Rate_Percentage DESC
LIMIT 10;


-- --------------------------------------------------------------------
-- SECTION 4: PROFITABILITY ANALYSIS
-- --------------------------------------------------------------------

-- Query 4.1: Overall Profit and Profit Margin
SELECT 
    ROUND(SUM(Quantity * UnitPrice), 2) as Total_Revenue,
    ROUND(SUM(Quantity * UnitCost), 2) as Total_Cost,
    ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Total_Profit,
    ROUND((SUM(Quantity * (UnitPrice - UnitCost)) / SUM(Quantity * UnitPrice)) * 100, 2) as Profit_Margin_Percentage
FROM transactions;

-- Query 4.2: Profitability by Product Category
SELECT 
    Category,
    ROUND(SUM(Quantity * UnitPrice), 2) as Revenue,
    ROUND(SUM(Quantity * UnitCost), 2) as Cost,
    ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Gross_Profit,
    ROUND((SUM(Quantity * (UnitPrice - UnitCost)) / SUM(Quantity * UnitPrice)) * 100, 2) as Gross_Margin_Percentage
FROM transactions
GROUP BY Category
ORDER BY Gross_Profit DESC;

-- Query 4.3: Top 10 Most Profitable Individual Products
SELECT 
    StockCode,
    Description,
    Category,
    ROUND(SUM(Quantity * UnitPrice), 2) as Revenue,
    ROUND(SUM(Quantity * (UnitPrice - UnitCost)), 2) as Product_Profit,
    ROUND((SUM(Quantity * (UnitPrice - UnitCost)) / NULLIF(SUM(Quantity * UnitPrice), 0)) * 100, 2) as Profit_Margin_Percentage
FROM transactions
WHERE Quantity > 0
GROUP BY StockCode, Description, Category
ORDER BY Product_Profit DESC
LIMIT 10;


-- --------------------------------------------------------------------
-- SECTION 5: CUSTOMER VALUATION & RFM RAW METRICS
-- --------------------------------------------------------------------

-- Query 5.1: Top 10 Customers by Total Spend
SELECT 
    CustomerID,
    Country,
    COUNT(DISTINCT InvoiceNo) as Order_Count,
    SUM(Quantity) as Total_Items_Bought,
    ROUND(SUM(Quantity * UnitPrice), 2) as Total_Spend
FROM transactions
GROUP BY CustomerID, Country
ORDER BY Total_Spend DESC
LIMIT 10;

-- Query 5.2: Base RFM Data Preparation Query
-- Note: '2026-06-02' is used as the snapshot date (1 day after the latest transaction)
-- Recency: Days since customer's last purchase date
-- Frequency: Number of unique invoices (excluding cancellations)
-- Monetary: Total net spend by customer
SELECT 
    CustomerID,
    Country,
    MIN(julianday('2026-06-02') - julianday(InvoiceDate)) as Recency_Days,
    COUNT(DISTINCT CASE WHEN Quantity > 0 THEN InvoiceNo END) as Frequency,
    ROUND(SUM(Quantity * UnitPrice), 2) as Monetary
FROM transactions
GROUP BY CustomerID, Country
ORDER BY CustomerID;
