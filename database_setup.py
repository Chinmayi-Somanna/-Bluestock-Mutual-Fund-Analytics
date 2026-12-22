import pandas as pd
import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
folder = base / "data" / "processed"

tables = {
    "01_fund_master.csv": "dim_fund",
    "02_nav_history.csv": "fact_nav",
    "03_aum_by_fund_house.csv": "fact_aum",
    "04_monthly_sip_inflows.csv": "fact_sip_industry",
    "05_category_inflows.csv": "fact_category_inflows",
    "06_industry_folio_count.csv": "fact_folio",
    "07_scheme_performance.csv": "fact_performance",
    "08_investor_transactions.csv": "fact_transactions",
    "09_portfolio_holdings.csv": "fact_portfolio",
    "10_benchmark_indices.csv": "fact_benchmark"
}

# Check all cleaned files exist
for filename in tables:
    if not (folder / filename).exists():
        raise FileNotFoundError(filename)

# Create database
conn = sqlite3.connect(base / "bluestock_mf.db")

for filename, table in tables.items():

    df = pd.read_csv(folder / filename)

    df.to_sql(
        table,
        conn,
        if_exists="replace",
        index=False
    )

    print(f"SUCCESS: {table} - {len(df)} rows")

# Display database tables
print("\nDATABASE TABLES:")

cursor = conn.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

for table in cursor.fetchall():
    print(table[0])

conn.close()

print("\nDATABASE CREATED SUCCESSFULLY!")