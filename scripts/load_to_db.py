"""Loads the cleaned dataset into a local SQLite database for SQL analysis."""
import sqlite3
import pandas as pd

df = pd.read_csv("data/retail_sales_clean.csv", parse_dates=["order_date"])
conn = sqlite3.connect("data/retail_sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)
conn.close()
print(f"Loaded {len(df)} rows into data/retail_sales.db (table: sales)")
