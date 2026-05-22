import sqlite3
import pandas as pd

conn = sqlite3.connect("users.db")

query = "SELECT * FROM users"

df = pd.read_sql_query(query, conn)

print(df)

conn.close()