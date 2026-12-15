import pandas as pd
from sqlalchemy import create_engine
from database import engine as pg_engine
sqlite_engine = create_engine("sqlite:///olist.db")
tables = [
    "customers",
    "geolocation",
    "order_items",
    "order_payments",
    "orders",
    "products",
]
print("Starting the transfer process...")
for table in tables:
    print(f"Transferring table: {table}...")
    df = pd.read_sql_table(table,con=pg_engine)
    df.to_sql(table,
        con=sqlite_engine,
        index=False,
        if_exists="replace",
        chunksize=10000,)
    print(f"Table {table} was successfully transferred. ✅ ({len(df):,} rows)")
print("All data has been successfully transferred to olist.db! 🎉")