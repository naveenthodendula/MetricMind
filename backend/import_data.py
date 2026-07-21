import pandas as pd
from sqlalchemy import create_engine
import os

# -----------------------------
# MySQL Connection
# -----------------------------
username = "root"
password = "naveen@328"   # <-- Replace with your password
host = "localhost"
port = "3306"
database = "metricmind"

from sqlalchemy.engine import URL
from sqlalchemy import create_engine

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host=host,
    port=int(port),
    database=database
)

engine = create_engine(connection_url)

# -----------------------------
# CSV Path
# -----------------------------
csv_path = r"D:\MetricMind\dataset\SampleSuperstore.csv"

print("CSV Exists:", os.path.exists(csv_path))

# -----------------------------
# Read CSV
# -----------------------------
df = pd.read_csv(csv_path, encoding="latin1")

# Clean column names
df.columns = (
    df.columns.str.strip()
              .str.replace(" ", "_")
              .str.replace("-", "_")
)

# -----------------------------
# Upload to MySQL
# -----------------------------
df.to_sql(
    "sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("✅ Dataset imported successfully!")
print(df.head())