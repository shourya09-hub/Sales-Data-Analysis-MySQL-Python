import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

query = """
SELECT
    category,
    SUM(sales) AS total_sales
FROM sales
GROUP BY category;
"""

df = pd.read_sql(query, connection)

plt.figure(figsize=(8,5))

plt.bar(df["category"], df["total_sales"])

plt.title("Total Sales by Category")

plt.xlabel("Category")

plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("output/category_sales.png")

plt.show()

connection.close()