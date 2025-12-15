import mysql.connector

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="your_mysql_password",
        database="Sushruta"
    )
    print("Connected Successfully ✅")
except Exception as e:
    print("Error:", e)
