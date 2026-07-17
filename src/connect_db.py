import mysql.connector
from src.config import DB_CONFIG

try:
    connection = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )

    if connection.is_connected():
        print("Connected to MySQL successfully!")

except mysql.connector.Error as err:
    print("Error:", err)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("Connection closed.")