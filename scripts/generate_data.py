"""
Generates a synthetic retail sales dataset (2 years, multi-region, multi-category)
with realistic messiness: missing values, duplicate rows, inconsistent text casing,
and outliers — so the cleaning step has real work to do.
"""
import numpy as np
import pandas as pd

np.random.seed(42)

REGIONS = ["North", "South", "East", "West", "Central"]
CATEGORIES = {
    "Electronics": ["Smartphone", "Laptop", "Headphones", "Smartwatch", "Tablet"],
    "Apparel": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress"],
    "Home & Kitchen": ["Blender", "Cookware Set", "Vacuum Cleaner", "Air Fryer", "Lamp"],
    "Beauty": ["Moisturizer", "Shampoo", "Perfume", "Lipstick", "Sunscreen"],
}
CHANNELS = ["Online", "In-Store", "Marketplace"]

n = 6000
rows = []
dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")

for i in range(n):
    date = np.random.choice(dates)
    category = np.random.choice(list(CATEGORIES.keys()), p=[0.35, 0.3, 0.2, 0.15])
    product = np.random.choice(CATEGORIES[category])
    region = np.random.choice(REGIONS)
    channel = np.random.choice(CHANNELS, p=[0.55, 0.3, 0.15])

    base_price = {
        "Electronics": np.random.uniform(1500, 60000),
        "Apparel": np.random.uniform(400, 4000),
        "Home & Kitchen": np.random.uniform(800, 12000),
        "Beauty": np.random.uniform(150, 2500),
    }[category]

    qty = np.random.randint(1, 6)
    discount_pct = np.random.choice([0, 5, 10, 15, 20, 25], p=[0.35, 0.2, 0.2, 0.1, 0.1, 0.05])
    unit_price = round(base_price, 2)
    revenue = round(unit_price * qty * (1 - discount_pct / 100), 2)

    customer_id = f"CUST{np.random.randint(1000, 3500)}"

    rows.append({
        "order_id": f"ORD{100000 + i}",
        "order_date": pd.Timestamp(date),
        "region": region if np.random.rand() > 0.03 else region.lower(),  # casing inconsistency
        "category": category,
        "product": product,
        "channel": channel,
        "quantity": qty,
        "unit_price": unit_price,
        "discount_pct": discount_pct,
        "revenue": revenue,
        "customer_id": customer_id,
    })

df = pd.DataFrame(rows)

# Inject messiness: missing values
for col in ["region", "discount_pct", "channel"]:
    idx = df.sample(frac=0.02, random_state=1).index
    df.loc[idx, col] = np.nan

# Inject duplicate rows
dupes = df.sample(frac=0.01, random_state=2)
df = pd.concat([df, dupes], ignore_index=True)

# Inject a few outlier revenue values (data entry errors)
outlier_idx = df.sample(n=5, random_state=3).index
df.loc[outlier_idx, "revenue"] = df.loc[outlier_idx, "revenue"] * 50

df.to_csv("data/retail_sales_raw.csv", index=False)
print(f"Generated {len(df)} rows -> data/retail_sales_raw.csv")
