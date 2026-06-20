# This script is used to load the data from the raw directory to the postgres database.

# Importing necessary libraries
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

# -------------------
# Paths
# -------------------
BASE_DIR = Path("C:/Users/mohit/OneDrive/Desktop/ecommerce-data-engineering")
RAW_DIR = BASE_DIR / "data" / "raw"

# -------------------
# PostgreSQL Config
# -------------------
USER = "postgres"
PASSWORD = "********"
HOST = "localhost"
PORT = "5432"
DB = "ecommerce_db"


engine = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"
)

# users table
users = pd.read_csv(RAW_DIR / "users.csv")

users.to_sql(
    "users",
    engine,
    if_exists="replace",
    index=False
)

# products table

products = pd.read_csv(RAW_DIR / "products.csv")

products.to_sql(
    "products",
    engine,
    if_exists="replace",
    index=False
)

# orders table

orders = pd.read_csv(RAW_DIR / "orders.csv")

orders.to_sql(
    "orders",
    engine,
    if_exists="replace",
    index=False
)

# events table

events = pd.read_csv(RAW_DIR / "events.csv")

events.to_sql(
    "events",
    engine,
    if_exists="replace",
    index=False
)