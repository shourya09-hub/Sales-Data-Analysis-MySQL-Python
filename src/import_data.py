import pandas as pd
import mysql.connector
from config import DB_CONFIG
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
csv_path = BASE_DIR / "data" / "Sample - Superstore.csv"

df = pd.read_csv(csv_path, encoding="latin1")


# Keep only required columns
df = df[
    [
        "Order ID",
        "Order Date",
        "Customer Name",
        "Region",
        "Category",
        "Product Name",
        "Sales",
        "Quantity",
        "Profit",
    ]
]

# Convert Order Date to MySQL DATE format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y"
).dt.strftime("%Y-%m-%d")

# Connect to MySQL
connection = mysql.connector.connect(**DB_CONFIG)
cursor = connection.cursor()

# SQL query
query = """
INSERT INTO sales
(order_id, order_date, customer_name, region,
category, product_name, sales, quantity, profit)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

# Insert rows
for row in df.itertuples(index=False):
    cursor.execute(query, tuple(row))

connection.commit()

print(f"{cursor.rowcount} rows inserted successfully!")

cursor.close()
connection.close()