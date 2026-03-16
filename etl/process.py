import pandas as pd
from sqlalchemy import create_engine
import os
import time

DB_URL = os.getenv("DB_URL")

# Wait for DB
for i in range(10):
    try:
        engine = create_engine(DB_URL)
        conn = engine.connect()
        conn.close()
        print("✅ Database connected")
        break
    except:
        print("Waiting for database...")
        time.sleep(5)

# Load CSV
df = pd.read_csv("/data/walmart.csv")

# Cleaning
df.columns = df.columns.str.lower()

# ✅ FIX ADA DI SINI
df["date"] = pd.to_datetime(df["date"], dayfirst=True)

df["weekly_sales"] = pd.to_numeric(df["weekly_sales"], errors="coerce")

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

# Insert to DB
df.to_sql("sales", engine, if_exists="replace", index=False)

print("✅ Data successfully loaded into PostgreSQL")
