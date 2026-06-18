# E-Commerce Analytics & Customer Segmentation Dashboard

An end-to-end data analytics and customer segmentation project designed for online retail transactions. This repository contains the raw data generator, the SQL database loader, advanced Python analytics, and comprehensive Power BI dashboards for business intelligence.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dashboard Preview](#dashboard-preview)
- [Project Structure](#project-structure)
- [How to Run the Pipeline](#-how-to-run-the-pipeline)
- [Customer RFM Segmentation](#-customer-rfm-segmentation-definitions)
- [Key Findings & Recommendations](#-key-findings--recommendations)
- [Technologies & Tools](#technologies--tools)
- [Installation & Setup](#installation--setup)
- [Usage Guide](#usage-guide)
- [Power BI Integration](#power-bi-integration)
- [Contributing](#contributing)

---

## Overview

This project provides a complete end-to-end analytics solution for e-commerce businesses. It combines:
- **Synthetic data generation** for realistic transaction scenarios
- **SQLite database** for efficient data storage and querying
- **Python analytics** for RFM segmentation and customer insights
- **Power BI dashboards** for interactive business intelligence
- **Actionable recommendations** based on data-driven insights

The pipeline automatically processes raw transaction data and generates clean, aggregated datasets ready for Power BI visualization.

---

## Dashboard Preview

### 📊 Power BI Dashboard Visualizations

The project includes comprehensive Power BI dashboards with the following components:

#### **Sales & Revenue Dashboard**
![Sales Dashboard](https://via.placeholder.com/1200x400?text=Sales+Revenue+Dashboard)

**Key Metrics:**
- Total Revenue by Country
- Monthly Revenue Trends
- Average Order Value (AOV) Analysis
- Revenue Growth Rate

#### **Customer Segmentation Dashboard**
![Customer Segmentation](https://via.placeholder.com/1200x400?text=Customer+Segmentation+Dashboard)

**Features:**
- RFM Score Distribution
- Customer Segment Breakdown (Champions, At Risk, Lost, etc.)
- Segment-wise Revenue Contribution
- Customer Lifetime Value (CLV) Analysis

#### **Product Performance Dashboard**
![Product Performance](https://via.placeholder.com/1200x400?text=Product+Performance+Dashboard)

**Analytics:**
- Top 10 Products by Revenue
- Product Category Performance
- Profit Margins by Category
- Units Sold Analysis

#### **Geographic Analysis Dashboard**
![Geographic Analysis](https://via.placeholder.com/1200x400?text=Geographic+Analysis+Dashboard)

**Coverage:**
- Country-wise Sales Distribution
- Regional Growth Trends
- Market Expansion Opportunities
- International Revenue Comparison

---

## 📁 Project Structure

```
E-Commerce-Analytics-Dashboard/
├── E-Commerce Analytics Dashboard/
│   ├── README.md                           # Project documentation
│   ├── data_generator.py                   # Synthetic data generation
│   ├── database_setup.py                   # SQLite database loader
│   ├── analytics.py                        # RFM segmentation & analytics
│   ├── sql_queries.sql                     # SQL queries for analysis
│   ├── POWER_BI_GUIDE.md                   # Power BI setup guide
│   ├── TABLEAU_GUIDE.md                    # Tableau setup guide
│   ├── data/
│   │   ├── transactions_raw.csv            # Raw transaction data
│   │   └── ecommerce.db                    # SQLite database
│   └── clean_data/
│       ├── customer_segmentation.csv       # RFM segmentation results
│       ├── monthly_revenue_trends.csv      # Revenue analysis
│       ├── product_performance.csv         # Product metrics
│       └── country_performance.csv         # Geographic analysis
├── Numpy Tutorial/                         # NumPy learning resources
├── Pandas Tutorial/                        # Pandas learning resources
└── anaconda_projects/                      # Environment configuration
```

**File Descriptions:**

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

If you ever need to regenerate the data or rebuild the database from scratch, open your terminal (PowerShell/Bash) in this directory and run:

### Step 1: Generate Raw Data
```bash
# Generate the raw transaction data (transactions_raw.csv)
python data_generator.py
```

### Step 2: Setup Database
```bash
# Setup the SQLite database (ecommerce.db)
python database_setup.py
```

### Step 3: Run Analytics
```bash
# Run the RFM analytics models and export clean data
python analytics.py
```

### Complete Pipeline Run
```bash
# Run all three steps at once
python data_generator.py && python database_setup.py && python analytics.py
```

**Output:**
- Raw data: `data/transactions_raw.csv`
- Database: `data/ecommerce.db`
- Clean data: `clean_data/*.csv` (ready for Power BI)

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
* **Recommendation:** Develop targeted expansion strategies for underperforming markets and plan promotional calendars around peak seasons.

### 2. Product Profitability
* **Home Decor** and **Kitchenware** drive the highest volume, but **Electronics** has a significantly higher net margin percentage (typically ~60%+ markup).
* Focus marketing efforts on the **Electronics** category to improve the overall store bottom line.
* **Recommendation:** Create bundled deals combining high-volume products with high-margin electronics to increase profitability.

### 3. Customer Retention
* Customers in the **At Risk** and **Can't Lose Them** segments represent a significant amount of historical revenue. A focused retention campaign targeted at these segments is the highest-ROI action.
* **Recommendation:** Implement personalized win-back campaigns with exclusive offers for at-risk customers and loyalty rewards for champions.

### 4. Geographic Opportunities
* **UK dominance** suggests market maturity. Emerging markets like Germany and France show untapped potential.
* **Recommendation:** Allocate 15-20% of marketing budget toward market expansion in high-potential regions.

---

## Technologies & Tools

### Core Technologies

| Technology | Version | Purpose |
|-----------|---------|---------|
| **Python** | 3.8+ | Data generation, analytics, automation |
| **SQLite** | Latest | Lightweight database for data storage |
| **Pandas** | 1.3+ | Data manipulation and analysis |
| **NumPy** | 1.20+ | Numerical computing |
| **Jupyter Notebook** | 6.0+ | Interactive analysis and documentation |
| **Power BI** | Latest | Interactive dashboards and visualizations |
| **Tableau** | Latest | Alternative BI visualization platform |

### Data Processing Stack

- **Data Generation:** Faker library for synthetic realistic data
- **Data Loading:** Python CSV & SQLite integration
- **Data Cleaning:** Pandas for data validation and transformation
- **Data Aggregation:** SQL queries and Pandas groupby operations
- **Statistical Analysis:** Numpy, Pandas, and Scikit-learn

### Visualization & BI Tools

- **Power BI Desktop:** Main business intelligence platform
- **Power BI Service:** Cloud-based reporting and sharing
- **Tableau:** Alternative visualization platform
- **Matplotlib & Seaborn:** Python-based statistical graphics

### Development Tools

- **Git:** Version control
- **Anaconda:** Environment management
- **VS Code:** Code editor
- **PowerShell/Bash:** Terminal/command line

---

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Anaconda or Miniconda (recommended)
- Power BI Desktop (for dashboard visualization)
- Git (for version control)
- 2GB free disk space

### Step 1: Clone the Repository

```bash
git clone https://github.com/sharukh101/E-Commerce-Analytics-Dashboard.git
cd E-Commerce-Analytics-Dashboard
```

### Step 2: Create Virtual Environment

```bash
# Using Conda
conda create -n ecommerce-analytics python=3.9
conda activate ecommerce-analytics

# OR using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install pandas numpy faker sqlite3 jupyter
```

Or install from requirements file (if available):
```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
python --version
pip list
```

---

## Usage Guide

### 1. Generate Synthetic Data

```bash
cd "E-Commerce Analytics Dashboard"
python data_generator.py
```

**Output:** `data/transactions_raw.csv` with 100,000+ synthetic transactions

### 2. Setup Database

```bash
python database_setup.py
```

**Output:** `data/ecommerce.db` with indexed tables for fast queries

### 3. Run Analytics Pipeline

```bash
python analytics.py
```

**Output:** Clean CSV files in `clean_data/` folder ready for Power BI

### 4. Explore with Jupyter

```bash
jupyter notebook
```

Open and run the analysis notebooks to:
- Explore raw data
- Understand data distributions
- Validate RFM segmentation
- Create custom visualizations

### 5. Visualize in Power BI

1. Open **Power BI Desktop**
2. Click **Get Data** → **CSV**
3. Navigate to `clean_data/` folder
4. Import all CSV files
5. Create relationships between tables
6. Build visualizations (see POWER_BI_GUIDE.md for detailed steps)

---

## Power BI Integration

### Connecting Data to Power BI

1. **Import CSV Files:**
   - Open Power BI Desktop
   - Select "Get Data" → "Text/CSV"
   - Choose files from `clean_data/` folder

2. **Create Data Relationships:**
   - Link `customer_segmentation.csv` to `monthly_revenue_trends.csv` on customer_id
   - Link `product_performance.csv` to `monthly_revenue_trends.csv` on product_id

3. **Build Visualizations:**
   - Revenue trends (Line chart)
   - Segment distribution (Pie chart)
   - Top products (Bar chart)
   - Geographic analysis (Map visualization)

### Recommended Power BI Reports

- **Executive Summary:** High-level KPIs and trends
- **Customer Analytics:** Segmentation and retention metrics
- **Product Performance:** Sales, margins, and inventory
- **Geographic Analysis:** Regional sales and growth
- **Operational Metrics:** Order frequency and AOV trends

---

## Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Commit with clear messages:**
   ```bash
   git commit -m "Add: Your feature description"
   ```
5. **Push to your fork:**
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Open a Pull Request** with description of changes

### Contribution Guidelines

- Follow PEP 8 Python style guidelines
- Add comments for complex logic
- Update documentation with changes
- Test your code before submitting

---

## License

This project is open source and available under the **MIT License**. See LICENSE file for more details.

---

## 📞 Support & Contact

For questions, issues, or feedback:

- **Open an Issue:** [GitHub Issues](https://github.com/sharukh101/E-Commerce-Analytics-Dashboard/issues)
- **Email:** Contact the project maintainer
- **Documentation:** Check the README and guide files

---

## 🔗 Useful Resources

- [Power BI Documentation](https://docs.microsoft.com/en-us/power-bi/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [RFM Segmentation Guide](https://en.wikipedia.org/wiki/RFM_(customer_value))
- [Tableau Documentation](https://help.tableau.com/)

---

## 📊 Project Statistics

- **Language Composition:** 72.5% Jupyter Notebook, 27.5% Python
- **Dataset Size:** 100,000+ synthetic transactions
- **Countries Covered:** 50+ countries
- **Product Categories:** 10 main categories
- **Customers Segmented:** 10 RFM segments

---

## Roadmap & Future Enhancements

- [ ] Machine Learning forecasting models
- [ ] Real-time data streaming integration
- [ ] Mobile-friendly Power BI reports
- [ ] Advanced cohort analysis
- [ ] Predictive customer lifetime value
- [ ] Automated email campaign recommendations

---

**Last Updated:** June 2026  
**Repository:** [E-Commerce-Analytics-Dashboard](https://github.com/sharukh101/E-Commerce-Analytics-Dashboard)  
**Author:** Sharukh ([@sharukh101](https://github.com/sharukh101))

---

**Happy Analyzing! 📊📈🚀**

For dashboard screenshots, live demos, or technical support, please reach out or visit the project repository.
