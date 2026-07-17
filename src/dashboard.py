import pandas as pd
import mysql.connector
from config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

queries = {
    "Total Sales":
        "SELECT SUM(sales) FROM sales",

    "Total Profit":
        "SELECT SUM(profit) FROM sales",

    "Total Orders":
        "SELECT COUNT(*) FROM sales",

    "Average Order Value":
        "SELECT AVG(sales) FROM sales",

    "Total Customers":
        "SELECT COUNT(DISTINCT customer_name) FROM sales",

    "Total Products":
        "SELECT COUNT(DISTINCT product_name) FROM sales"
}

print("="*45)
print("      SALES DASHBOARD SUMMARY")
print("="*45)

kpi = []

for title, query in queries.items():

    value = pd.read_sql(query, connection).iloc[0,0]

    kpi.append([title, value])

kpi_df = pd.DataFrame(kpi, columns=["Metric","Value"])

kpi_df.to_csv("output/dashboard_summary.csv", index=False)

print("Dashboard summary exported!")