"""
ETL step: loads the raw retail sales export and produces an analysis-ready dataset.

Cleaning steps:
1. Drop exact duplicate rows.
2. Standardize text casing (region).
3. Impute missing categorical values with 'Unknown', missing discount with 0.
4. Cap outlier revenue values using the IQR method.
5. Add derived columns (year, month, net_revenue check) for analysis.
"""
import numpy as np
import pandas as pd

df = pd.read_csv("data/retail_sales_raw.csv", parse_dates=["order_date"])

before = len(df)
df = df.drop_duplicates()
print(f"Removed {before - len(df)} duplicate rows")

df["region"] = df["region"].str.strip().str.title()
df["region"] = df["region"].fillna("Unknown")
df["channel"] = df["channel"].fillna("Unknown")
df["discount_pct"] = df["discount_pct"].fillna(0)

# Outlier handling on revenue via IQR capping, done per category since price
# ranges differ a lot across categories (electronics vs. beauty, for example).
def cap_outliers(group):
    q1, q3 = group["revenue"].quantile([0.25, 0.75])
    iqr = q3 - q1
    upper = q3 + 1.5 * iqr
    group["revenue"] = np.where(group["revenue"] > upper, upper, group["revenue"])
    return group

before_total = df["revenue"].sum()
df = df.groupby("category", group_keys=False)[df.columns].apply(cap_outliers)
print(f"Outlier capping adjusted total revenue by {before_total - df['revenue'].sum():,.2f}")

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month_name()
df["quarter"] = df["order_date"].dt.quarter

df.to_csv("data/retail_sales_clean.csv", index=False)
print(f"Saved {len(df)} clean rows -> data/retail_sales_clean.csv")
