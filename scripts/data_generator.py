# This script is used to generate fake data for the ecommerce database by me and Ai(chatgpt) both.

from faker import Faker
import pandas as pd
import random
from pathlib import Path

# -----------------------------
# Setup
# -----------------------------
fake = Faker()

random.seed(42)

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(
    "C:/Users/mohit/OneDrive/Desktop/ecommerce-data-engineering"
)

RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

print(f"Saving files to: {RAW_DIR}")

# -----------------------------
# Config
# -----------------------------
NUM_USERS = 5000
NUM_PRODUCTS = 300
NUM_ORDERS = 50000
NUM_EVENTS = 200000

countries = [
    "India",
    "USA",
    "Canada",
    "Germany",
    "UK",
    "Australia",
    "France",
    "Japan"
]

product_categories = {
    "Electronics": (100, 2000),
    "Fashion": (20, 300),
    "Books": (5, 80),
    "Home": (30, 500),
    "Sports": (15, 400),
    "Beauty": (10, 250)
}

event_types = [
    "view_product",
    "add_to_cart",
    "remove_from_cart",
    "wishlist",
    "purchase"
]

order_statuses = [
    "completed",
    "cancelled",
    "returned",
    "processing"
]

# -----------------------------
# Generate Users
# -----------------------------
users = []

for user_id in range(1, NUM_USERS + 1):

    signup_date = fake.date_between(
        start_date="-3y",
        end_date="today"
    )

    users.append({
        "user_id": user_id,
        "name": fake.name(),
        "email": fake.unique.email(),
        "signup_date": signup_date,
        "country": random.choice(countries)
    })

users_df = pd.DataFrame(users)

# -----------------------------
# Generate Products
# -----------------------------
products = []

for product_id in range(1, NUM_PRODUCTS + 1):

    category = random.choice(
        list(product_categories.keys())
    )

    price_range = product_categories[category]

    products.append({
        "product_id": product_id,
        "product_name": fake.catch_phrase(),
        "category": category,
        "price": round(
            random.uniform(
                price_range[0],
                price_range[1]
            ),
            2
        )
    })

products_df = pd.DataFrame(products)

# -----------------------------
# Repeated User Behavior
# -----------------------------
active_users = random.choices(
    population=users_df["user_id"].tolist(),
    k=NUM_ORDERS * 3
)

popular_products = random.choices(
    population=products_df["product_id"].tolist(),
    k=NUM_EVENTS * 2
)

# -----------------------------
# Generate Orders
# -----------------------------
orders = []

for order_id in range(1, NUM_ORDERS + 1):

    user_id = random.choice(active_users)

    # Add product_id
    product_id = random.choice(
        products_df["product_id"].tolist()
    )

    # Get signup date for realism
    signup_date = users_df.loc[
        users_df["user_id"] == user_id,
        "signup_date"
    ].values[0]

    order_time = fake.date_time_between(
        start_date=pd.to_datetime(signup_date),
        end_date="now"
    )

    total_amount = round(
        random.uniform(20, 5000),
        2
    )

    orders.append({
        "order_id": order_id,
        "user_id": user_id,
        "product_id": product_id,
        "order_time": order_time,
        "total_amount": total_amount,
        "status": random.choices(
            order_statuses,
            weights=[70, 10, 10, 10]
        )[0]
    })

orders_df = pd.DataFrame(orders)

# -----------------------------
# Generate Events
# -----------------------------
events = []

for event_id in range(1, NUM_EVENTS + 1):

    user_id = random.choice(active_users)

    product_id = random.choice(
        popular_products
    )

    signup_date = users_df.loc[
        users_df["user_id"] == user_id,
        "signup_date"
    ].values[0]

    event_time = fake.date_time_between(
        start_date=pd.to_datetime(signup_date),
        end_date="now"
    )

    event_type = random.choices(
        event_types,
        weights=[50, 20, 5, 10, 15]
    )[0]

    events.append({
        "event_id": event_id,
        "user_id": user_id,
        "event_type": event_type,
        "event_time": event_time,
        "product_id": product_id
    })

events_df = pd.DataFrame(events)

# -----------------------------
# Save CSVs
# -----------------------------
users_df.to_csv(
    RAW_DIR / "users.csv",
    index=False
)

products_df.to_csv(
    RAW_DIR / "products.csv",
    index=False
)

orders_df.to_csv(
    RAW_DIR / "orders.csv",
    index=False
)

events_df.to_csv(
    RAW_DIR / "events.csv",
    index=False
)

# -----------------------------
# Validation
# -----------------------------
print("\nFiles Generated Successfully!\n")

print("Saved Files:")

print(RAW_DIR / "users.csv")
print(RAW_DIR / "products.csv")
print(RAW_DIR / "orders.csv")
print(RAW_DIR / "events.csv")

print("\nRow Counts:")

print(f"Users: {len(users_df)}")
print(f"Products: {len(products_df)}")
print(f"Orders: {len(orders_df)}")
print(f"Events: {len(events_df)}")