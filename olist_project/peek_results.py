import duckdb
import pandas as pd

# Connect to the database dbt created
con = duckdb.connect('olist.duckdb')

# Query your final Mart
df = con.execute("SELECT * FROM mart_monthly_revenue").df()

# Print the top 10 rows
print("--- MONTHLY REVENUE REPORT ---")
print(df.head(10))

con.close()