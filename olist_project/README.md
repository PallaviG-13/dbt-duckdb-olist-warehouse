📂 Olist E-Commerce Data Warehouse
An end-to-end data engineering project that transforms raw e-commerce data from Olist (a Brazilian marketplace) into a professional analytics-ready warehouse using the Modern Data Stack.

🎯 Project Overview
The goal of this project was to take 100k+ rows of messy, disconnected CSV files and build a structured, automated pipeline. The final output is a business dashboard that tracks monthly revenue and key performance indicators (KPIs).

🛠️ The Tech Stack
Database: DuckDB (High-performance analytical engine)

Transformation: dbt (data build tool) (SQL modeling and lineage)

Dashboard: Streamlit (Python-based web app)

Language: SQL & Python

🏗️ Architecture (Medallion Pattern)
I implemented a Medallion Architecture to ensure data quality at every step:

Bronze (Raw): Original Olist CSV files containing orders, payments, and products.

Silver (Staging): Cleaned data with proper types, renamed columns, and handled nulls (stg_orders, stg_payments).

Gold (Marts): Business-level tables.

fct_orders: Joins staging tables into one "Source of Truth" for every order.

mart_monthly_revenue: Aggregated metrics for high-level reporting.

🧪 Data Quality & Testing
Data integrity is maintained through automated dbt tests:

Unique: Ensures order_id is never duplicated.

Not Null: Ensures critical fields are never empty.

Relationship Tests: Ensures every order item maps back to a valid order.

🚀 How to Run the Project
1. Setup Environment
Bash
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt

2. Run the Data Pipeline
Bash
dbt run

3. Run Data Tests
Bash
dbt test

4. Launch the Dashboard
Bash
streamlit run app.py

📊 Key Insights Captured
Revenue Trends: Visualizing the growth of the marketplace month-over-month.

Operational Health: Tracking the ratio of "Delivered" vs. "Canceled" orders.

Order Value: Calculating the average spend per customer to identify high-value segments.

Author
"PALLAVI G"
