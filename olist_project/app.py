import streamlit as st
import duckdb
import plotly.express as px

# Set page title
st.set_page_config(page_title="Olist Business Overview", layout="wide")

st.title("📂 Olist Data Warehouse Dashboard")
st.markdown("This dashboard is powered by **dbt**, **DuckDB**, and **Streamlit**.")

# Connect to our DuckDB
con = duckdb.connect('olist.duckdb')

# Pull data from the Mart we built
df = con.execute("SELECT * FROM mart_monthly_revenue ORDER BY revenue_month ASC").df()

# --- TOP LEVEL METRICS ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Revenue", f"${df['total_revenue'].sum():,.2f}")
with col2:
    st.metric("Total Orders", f"{df['total_orders'].sum():,}")
with col3:
    st.metric("Avg Order Value", f"${df['total_revenue'].sum() / df['total_orders'].sum():,.2f}")

st.divider()

# --- REVENUE CHART ---
st.subheader("Monthly Revenue Trend")
fig = px.line(df, x='revenue_month', y='total_revenue', 
              markers=True, 
              labels={'revenue_month': 'Month', 'total_revenue': 'Revenue ($)'},
              template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

# --- DATA TABLE ---
with st.expander("View Raw Monthly Data"):
    st.dataframe(df, use_container_width=True)

con.close()