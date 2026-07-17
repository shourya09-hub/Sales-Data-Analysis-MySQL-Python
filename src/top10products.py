import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

query = """
SELECT
product_name,
SUM(sales) AS total_sales
FROM sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;
"""

df = pd.read_sql(query, connection)

plt.figure(figsize=(12,6))

plt.barh(df["product_name"], df["total_sales"])

plt.title("Top 10 Products by Sales")

plt.xlabel("Sales")

plt.tight_layout()

plt.savefig("output/top10_products.png")

plt.show()