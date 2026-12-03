
import pandas as pd
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Load Environment Variables
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

# MySQL Connection
username = os.getenv("IMPORT_DB_USERNAME")
password = os.getenv("IMPORT_DB_PASSWORD")
host = os.getenv("IMPORT_DB_HOST", "localhost")
port = int(os.getenv("IMPORT_DB_PORT", "3306"))
database = os.getenv("IMPORT_DB_NAME", "metricmind")

if not username or not password:
    raise ValueError("Import database credentials are missing. Check backend/.env")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host=host,
    port=port,
    database=database
)

engine = create_engine(connection_url)

# CSV Path
csv_path = r"D:\MetricMind\dataset\SampleSuperstore.csv"

print("CSV Exists:", os.path.exists(csv_path))

# Read CSV
df = pd.read_csv(csv_path, encoding="latin1")

# Clean column names
df.columns = (
    df.columns.str.strip()
              .str.replace(" ", "_")
              .str.replace("-", "_")
)

# Upload to MySQL
df.to_sql(
    "sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Dataset imported successfully!")
print(df.head())

engine.dispose()
