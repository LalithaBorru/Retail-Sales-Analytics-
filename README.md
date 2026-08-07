# Retail Sales Analytics Project

**A self-contained analytics project simulating a real retail business problem: turning 6,000+ messy raw transaction records into clean data, SQL-driven insights, and a dashboard-style visual summary for business stakeholders.**

## Business Problem

A multi-region retailer selling across four categories (Electronics, Apparel, Home & Kitchen, Beauty) and three channels (Online, In-Store, Marketplace) wants to understand: *Where is revenue coming from, which products and channels perform best, and where should the business focus next quarter?*

## Tools & Skills Demonstrated

| Area | Tools |
|---|---|
| Data generation & ETL | Python (Pandas, NumPy) |
| Data cleaning | Deduplication, missing-value imputation, category-aware outlier capping (IQR method) |
| Database & querying | SQLite, SQL (aggregations, window functions, CTEs) |
| Statistical/business analysis | Revenue trends, QoQ growth, repeat-customer analysis |
| Visualization | Matplotlib, Seaborn (dashboard-style summary) |

## Project Structure

```
retail-sales-analytics/
├── data/
│   ├── retail_sales_raw.csv      # synthetic raw export (messy, by design)
│   ├── retail_sales_clean.csv    # after ETL
│   └── retail_sales.db           # SQLite DB used for SQL analysis
├── scripts/
│   ├── generate_data.py          # synthetic dataset generator
│   ├── clean_data.py             # ETL / cleaning logic
│   ├── load_to_db.py             # loads clean data into SQLite
│   └── analysis_dashboard.py     # EDA + dashboard visualization
├── sql/
│   └── analysis_queries.sql      # 7 business-question SQL queries
├── visuals/
│   └── dashboard_overview.png    # 4-panel dashboard summary
└── README.md
```

## Pipeline

1. **`generate_data.py`** — creates a realistic raw dataset with intentional messiness (duplicates, missing values, inconsistent text casing, outliers) to mirror a real-world export.
2. **`clean_data.py`** — the ETL step: removes duplicates, standardizes text, imputes missing values, and caps outliers per category using the IQR method.
3. **`load_to_db.py`** — loads the clean dataset into a SQLite database for SQL analysis.
4. **`sql/analysis_queries.sql`** — 7 queries answering real business questions (revenue by region, monthly trend, top products, channel performance, repeat customers, category performance by region, QoQ growth).
5. **`analysis_dashboard.py`** — Python-based EDA producing a 4-panel dashboard: monthly revenue trend, revenue by region, category share, and channel performance.

## Key Insights

- **Electronics drives the business**: it accounts for roughly 84% of total revenue despite being one of four categories — a concentration risk worth flagging to stakeholders.
- **Central and South regions lead**, but the gap to the lowest-performing region is relatively narrow, suggesting revenue is fairly evenly spread geographically rather than concentrated in one hub.
- **Online is the dominant channel**, generating more revenue than In-Store and Marketplace combined — a signal to prioritize digital experience investment.
- **Monthly revenue is volatile** rather than steadily trending, which would prompt a follow-up into promotional calendars or seasonality drivers.

## How to Run

```bash
pip install pandas numpy matplotlib seaborn
python scripts/generate_data.py
python scripts/clean_data.py
python scripts/load_to_db.py
python scripts/analysis_dashboard.py
sqlite3 data/retail_sales.db < sql/analysis_queries.sql   # or run via any SQLite client
```

## Notes

The dataset is synthetically generated (see `generate_data.py`) so the project is fully reproducible and shareable without any confidentiality concerns — while still modeling the kind of cleaning, querying, and reporting challenges found in real retail sales data.
