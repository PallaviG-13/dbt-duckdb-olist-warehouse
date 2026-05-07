# 🛒 Olist E-Commerce Data Warehouse  
### End-to-End Modern Data Engineering Project

![Python](https://img.shields.io/badge/Python-Data%20Engineering-blue?style=for-the-badge&logo=python)
![SQL](https://img.shields.io/badge/SQL-Analytics-orange?style=for-the-badge&logo=mysql)
![dbt](https://img.shields.io/badge/dbt-Transformation-ff694b?style=for-the-badge&logo=dbt)
![DuckDB](https://img.shields.io/badge/DuckDB-Data%20Warehouse-yellow?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge&logo=streamlit)

---

# 📌 Project Overview

This project demonstrates an end-to-end modern data engineering workflow using the **Olist Brazilian E-Commerce Dataset**.  

The objective was to transform **100k+ rows of raw and disconnected CSV files** into a scalable, analytics-ready data warehouse capable of powering business intelligence dashboards and KPI reporting.

The project follows the **Modern Data Stack** approach by integrating:
- **DuckDB** for analytics storage
- **dbt** for transformation and testing
- **Streamlit** for interactive dashboarding
- **SQL & Python** for data engineering workflows

---

# 🎯 Business Goals

✔ Build a structured data warehouse from raw files  
✔ Automate data cleaning and transformation  
✔ Create reliable analytical models  
✔ Implement data quality testing  
✔ Deliver business-ready KPIs and dashboards  

---

# 🛠️ Tech Stack

| Category | Tools Used |
|---|---|
| Database | DuckDB |
| Transformation | dbt (data build tool) |
| Dashboard | Streamlit |
| Programming | SQL, Python |
| Data Source | Olist E-Commerce Dataset |

---

# 🏗️ Data Architecture (Medallion Architecture)

The project follows the **Medallion Architecture** to improve data reliability and maintainability.

## 🥉 Bronze Layer — Raw Data
Contains original raw CSV files from Olist:
- Orders
- Customers
- Payments
- Products
- Order Items

Raw data is ingested without modifications.

---

## 🥈 Silver Layer — Staging & Cleaning
Data is cleaned and standardized using dbt staging models.

### Key Transformations:
- Renamed columns for consistency
- Corrected data types
- Removed null inconsistencies
- Standardized timestamps
- Prepared relational joins

### Example Models:
- `stg_orders`
- `stg_payments`
- `stg_customers`

---

## 🥇 Gold Layer — Business Marts
Business-focused analytical models created for reporting and dashboarding.

### Fact Table
### `fct_orders`
Unified source of truth combining:
- Orders
- Payments
- Products
- Customers

### Aggregated Mart
### `mart_monthly_revenue`
Provides:
- Monthly revenue trends
- KPI calculations
- Business reporting metrics

---

# 🧪 Data Quality & Testing

Automated dbt tests ensure high-quality and trustworthy data pipelines.

## Tests Implemented

### ✅ Unique Tests
Ensures:
- `order_id` values are never duplicated

### ✅ Not Null Tests
Ensures:
- Critical business fields are always populated

### ✅ Relationship Tests
Validates:
- Every order item correctly maps to a valid order

---

# 🚀 Project Workflow

```bash
Raw CSV Files
      ↓
DuckDB Warehouse
      ↓
dbt Staging Models
      ↓
dbt Fact & Mart Models
      ↓
Streamlit Dashboard
```

---

# ⚙️ How to Run the Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/olist-ecommerce-data-warehouse.git
cd olist-ecommerce-data-warehouse
```

---

## 2️⃣ Setup Virtual Environment

```bash
python -m venv venv
```

### Windows
```bash
venv\Scripts\activate
```

### Mac/Linux
```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Run dbt Models

```bash
dbt run
```

---

## 5️⃣ Execute Data Quality Tests

```bash
dbt test
```

---

## 6️⃣ Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

# 📊 Key Business Insights

## 📈 Revenue Trends
Analyzed month-over-month revenue growth patterns across the marketplace.

## 🚚 Operational Performance
Tracked:
- Delivered orders
- Canceled orders
- Fulfillment efficiency

## 💰 Customer Spending Analysis
Calculated average customer order value to identify:
- High-value customers
- Purchasing behavior trends

## 📦 Marketplace Performance
Monitored overall business health through KPI dashboards and aggregated metrics.

---

# 📷 Dashboard Preview

_Add dashboard screenshots here_

```md
![Dashboard](dashboard.png)
```

---

# 🌟 Key Features

✔ End-to-End Data Engineering Pipeline  
✔ Medallion Architecture Implementation  
✔ Automated dbt Testing  
✔ Scalable Analytical Data Models  
✔ Interactive Streamlit Dashboard  
✔ Business KPI Monitoring  
✔ SQL-Based Data Transformation  
✔ Analytics-Ready Data Warehouse  

---

# 📁 Project Structure

```bash
olist-ecommerce-data-warehouse/
│
├── data/
├── models/
│   ├── staging/
│   ├── marts/
│
├── tests/
├── app.py
├── requirements.txt
├── dbt_project.yml
└── README.md
```

---

# 👩‍💻 Author

## **Pallavi G**

Aspiring Data Analyst & Data Engineer passionate about:
- Data Analytics
- Business Intelligence
- Data Engineering
- Dashboard Development
- Modern Data Stack Technologies

---
⭐ If you found this project useful, feel free to star the repository!
