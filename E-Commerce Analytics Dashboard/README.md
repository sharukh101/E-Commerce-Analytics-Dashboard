# E-Commerce Analytics & Customer Segmentation Dashboard

An end-to-end data analytics and customer segmentation project designed for online retail transactions. This repository contains the raw data generator, the SQL database loader, advanced Python analytical workflows (including RFM customer segmentation), and complete step-by-step instructions to build dashboards in **Power BI** and **Tableau**.

---

## 📁 Project Structure

* **`data_generator.py`**: Python script to generate the synthetic transactions dataset (`data/transactions_raw.csv`).
* **`database_setup.py`**: Python script to load the raw CSV into an SQLite database (`data/ecommerce.db`) with appropriate indices.
* **`sql_queries.sql`**: Comprehensive SQL queries to perform metrics, top categories, AOV, and customer summaries.
* **`analytics.py`**: Python script executing advanced **RFM Customer Segmentation** and exports clean aggregated CSVs to the `clean_data` folder.
* **`POWER_BI_GUIDE.md`**: Guide for data modeling and dashboard creation in Power BI.
* **`TABLEAU_GUIDE.md`**: Guide for data joins and dashboard views in Tableau.
* **`clean_data/`**: Target folder containing ready-to-import analytics outputs:
  * `customer_segmentation.csv` (RFM scores and customer segment tags)
  * `monthly_revenue_trends.csv` (Revenue, costs, profits, AOV over a 12-month period)
  * `product_performance.csv` (Category breakdowns, profit margins, and units sold)
  * `country_performance.csv` (Aggregated sales, orders, and profit margins per country)

---

## 🚀 How to Run the Pipeline

If you ever need to regenerate the data or rebuild the database from scratch, open your terminal (PowerShell) in this directory and run:

```bash
# 1. Generate the raw transaction data (transactions_raw.csv)
python data_generator.py

# 2. Setup the SQLite database (ecommerce.db)
python database_setup.py

# 3. Run the RFM analytics models and export clean data
python analytics.py
```

---

## 📊 Customer RFM Segmentation Definitions

Using the **Recency, Frequency, and Monetary (RFM)** model, our Python analytics pipeline automatically groups customers into the following segments to enable targeted marketing actions:

| Segment Name | Description | Marketing Strategy |
| :--- | :--- | :--- |
| **Champions** | Bought recently, buy frequently, and spend the most. | Reward them. Promote new products and loyalty programs. |
| **Loyal Customers** | Buy regularly and spend well. Responsive to promotions. | Up-sell high-value products. Ask for reviews/testimonials. |
| **Potential Loyalists** | Recent customers with good average spend and average frequency. | Offer a membership program or discount code for next purchase. |
| **New Customers** | High recency (bought very recently) but low frequency. | Send welcome emails and standard tutorials. |
| **Promising** | Recent shoppers but haven't spent much. | Introduce popular categories and recommendations. |
| **Need Attention** | Average recency, frequency, and monetary values. | Send limited-time offers or bundle discount coupons. |
| **About to Sleep** | Low recency and frequency. Risk of losing them. | Share updates about popular products or reactivation discounts. |
| **At Risk** | Spent big and bought often, but hasn't bought in a long time. | Send personalized "We miss you" emails with massive discounts. |
| **Can't Lose Them** | Historically high value but haven't bought recently. | Reach out directly with custom offers or surveys to learn why they left. |
| **Lost Customers** | Lowest scores in all RFM categories. | Ignore or run automated re-engagement email campaigns. |

---

## 📈 Key Findings & Recommendations

### 1. Revenue Dynamics
* High dependency on the **United Kingdom** market (approx. 80-82% of revenue). Expansion into Germany and France presents a major growth opportunity.
* Average Order Value (AOV) is highly correlated with seasonal promotions (e.g., Q4 holiday sales). 

### 2. Product Profitability
* **Home Decor** and **Kitchenware** drive the highest volume, but **Electronics** has a significantly higher net margin percentage (typically ~60%+ markup). 
* Focus marketing efforts on the **Electronics** category to improve the overall store bottom line.

### 3. Customer Retention
* Customers in the **At Risk** and **Can't Lose Them** segments represent a significant amount of historical revenue. A focused retention campaign targeted at these segments is the highest-ROI action the company can take immediately.
