import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# postgres config
# -----------------------------

USER = "postgres"
PASSWORD = "********"
HOST = "localhost"
PORT = "5432"

# --------------------------------
# Source Database (ecommerce_db)
# -------------------------------
source_engine = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/ecommerce_db"
)


# ------------------------------------
# Destination Database (analytics_db)
# ------------------------------------
dest_engine = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/analytics_db"
)

# --------------------------------
# Tables to Move
# --------------------------------
tables = [
    "users",
    "products",
    "orders",
    "events"
]

# --------------------------------
# Copy Tables
# --------------------------------
for table in tables:

    print(f"Loading table: {table}")

    # Read from source DB
    df = pd.read_sql(
        f"SELECT * FROM {table}",
        source_engine
    )

    # Load into analytics_db.raw schema
    df.to_sql(
        name=table,
        con=dest_engine,
        schema="raw",
        if_exists="replace",
        index=False
    )

    print(f"{table} loaded successfully.")

print("\nAll tables moved to analytics_db.raw")