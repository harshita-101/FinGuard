import mysql.connector
import pandas as pd
import os

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MYSQL_PASSWORD"),
    database="finguard_db"
)

if conn.is_connected():
    print("MySQL connection successful!")

# CSV File Path
csv_path = "../dataset/PS_20174392719_1491204439457_log.csv"

insert_query = """
INSERT INTO transactions (
    step, type, amount, nameOrig,
    oldbalanceOrg, newbalanceOrig,
    nameDest, oldbalanceDest,
    newbalanceDest, isFraud, isFlaggedFraud
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

for chunk in pd.read_csv(csv_path, chunksize=10000):

    data = [tuple(row) for row in chunk.itertuples(index=False, name=None)]

    print("Batch records:", len(data))

    cursor = conn.cursor()
    cursor.executemany(insert_query, data)
    conn.commit()

    print("Batch inserted successfully!")


cursor.close()
conn.close()

print("CSV import completed!")