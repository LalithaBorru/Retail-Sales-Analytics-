"""
Exploratory analysis + a dashboard-style summary figure built with
Pandas/NumPy/Matplotlib/Seaborn — the kind of quick-turnaround visual
a BI tool like Power BI/Tableau would also produce, done here in Python
to show the underlying analysis logic.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv("data/retail_sales_clean.csv", parse_dates=["order_date"])

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Retail Sales Analytics — Business Overview (2024–2025)", fontsize=16, fontweight="bold")

# 1. Monthly revenue trend
monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
monthly.index = monthly.index.to_timestamp()
axes[0, 0].plot(monthly.index, monthly.values, marker="o", color="#2E86AB")
axes[0, 0].set_title("Monthly Revenue Trend")
axes[0, 0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1e6:.1f}M"))
axes[0, 0].tick_params(axis="x", rotation=45)

# 2. Revenue by region
region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
sns.barplot(x=region_rev.values, y=region_rev.index, ax=axes[0, 1], palette="Blues_r")
axes[0, 1].set_title("Revenue by Region")
axes[0, 1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1e6:.0f}M"))

# 3. Category share (pie)
cat_rev = df.groupby("category")["revenue"].sum()
axes[1, 0].pie(cat_rev.values, labels=cat_rev.index, autopct="%1.0f%%", startangle=90,
               colors=sns.color_palette("Set2"))
axes[1, 0].set_title("Revenue Share by Category")

# 4. Channel performance
channel_rev = df.groupby("channel")["revenue"].sum().sort_values(ascending=False)
sns.barplot(x=channel_rev.index, y=channel_rev.values, ax=axes[1, 1], palette="Greens_r")
axes[1, 1].set_title("Revenue by Sales Channel")
axes[1, 1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1e6:.0f}M"))

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("visuals/dashboard_overview.png", dpi=150)
print("Saved visuals/dashboard_overview.png")

# Quick stats summary for the README / insights section
print("\n--- Key stats ---")
print(f"Total revenue: ₹{df['revenue'].sum():,.0f}")
print(f"Total orders: {df['order_id'].nunique():,}")
print(f"Avg order value: ₹{df['revenue'].mean():,.0f}")
top_region = region_rev.idxmax()
print(f"Top region: {top_region} (₹{region_rev.max():,.0f})")
top_category = cat_rev.idxmax()
print(f"Top category: {top_category} (₹{cat_rev.max():,.0f})")
