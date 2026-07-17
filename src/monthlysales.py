import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

query = """
SELECT
MONTH(order_date) AS month,
SUM(sales) AS total_sales
FROM sales
GROUP BY MONTH(order_date)
ORDER BY MONTH(order_date);
"""

df = pd.read_sql(query, connection)

plt.figure(figsize=(10,5))
plt.plot(df["month"], df["total_sales"], marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.savefig("output/monthly_sales.png")

plt.show()