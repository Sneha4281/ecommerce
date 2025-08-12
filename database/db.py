import os
import psycopg2
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return psycopg2.connect(
        dbname=os.getenv("DBNAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def load_csv_to_table(file_path, table_name):
    print(f"Loading {file_path} into {table_name}...")
    df = pd.read_csv(file_path)
    conn = get_conn()
    cur = conn.cursor()

    cols = ",".join(df.columns)
    placeholders = ",".join(["%s"] * len(df.columns))

    for _, row in df.iterrows():
        values = [None if pd.isna(x) else x for x in row]
        sql = f"INSERT INTO {table_name} ({cols}) VALUES ({placeholders}) ON CONFLICT DO NOTHING"
        cur.execute(sql, values)

    conn.commit()
    cur.close()
    conn.close()
    print(f" Loaded {len(df)} rows into {table_name}")

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # directory of this script (database/)
    DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))  # ../data relative to this script

    print(f"Using data directory: {DATA_DIR}")
    print(f"Files in data directory: {os.listdir(DATA_DIR)}")

    load_csv_to_table(os.path.join(DATA_DIR, "users.csv"), "users")
    load_csv_to_table(os.path.join(DATA_DIR, "orders.csv"), "orders")
    load_csv_to_table(os.path.join(DATA_DIR, "products.csv"), "products")
    load_csv_to_table(os.path.join(DATA_DIR, "order_items.csv"), "order_items")

    print(" All CSV files loaded successfully!")
