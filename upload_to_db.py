import mysql.connector
import pandas as pd

# 1. Connect to MySQL
db = mysql.connector.connect(
    host="127.0.0.1", 
    user="root",
    password="",
    database="airline_system",
    port=3307    
)
cursor = db.cursor()

# 2. Load the CSV
df = pd.read_csv('airline_dataset.csv')

# 3. Insert into MySQL
for index, row in df.iterrows():
    sql = "INSERT INTO flights (airline, price, duration_min, stops, rating, dep_hour) VALUES (%s, %s, %s, %s, %s, %s)"
    values = (row['Airline'], int(row['Price']), int(row['Duration_Min']), int(row['Stops']), float(row['Customer_Rating']), int(row['Departure_Hour']))
    cursor.execute(sql, values)

db.commit()
print(f"Successfully uploaded {len(df)} records to MySQL!")