import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

query = """
SELECT
    region,
    SUM(sales) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;
"""

df = pd.read_sql(query, connection)

plt.figure(figsize=(8,5))
plt.bar(df["region"], df["total_sales"])
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/region_sales.png")
plt.show()