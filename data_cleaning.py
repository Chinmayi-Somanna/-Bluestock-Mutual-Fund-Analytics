import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent

raw = base / "data" / "raw"
processed = base / "data" / "processed"

processed.mkdir(parents=True, exist_ok=True)

files = sorted(raw.glob("[0-9][0-9]_*.csv"))

if len(files) != 10:
    raise ValueError("Expected 10 original CSV files.")

for file in files:

    df = pd.read_csv(file)
    before = len(df)

    # Remove duplicate records
    df = df.drop_duplicates().copy()

    # Clean text columns
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].str.strip()

    # Standardise date columns
    for col in df.columns:
        if col == "date" or col.endswith("_date"):
            df[col] = pd.to_datetime(
                df[col], errors="coerce"
            )

    # Clean NAV history
    if file.name == "02_nav_history.csv":
        df = df.dropna(subset=["amfi_code", "date"])
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df = df.sort_values(["amfi_code", "date"])
        df = df.drop_duplicates(["amfi_code", "date"])
        df["nav"] = df.groupby("amfi_code")["nav"].ffill()
        df = df[df["nav"] > 0]

        df["daily_return_pct"] = (
            df.groupby("amfi_code")["nav"].pct_change() * 100
        )

    # Clean investor transactions
    if file.name == "08_investor_transactions.csv":
        df["amount_inr"] = pd.to_numeric(
            df["amount_inr"], errors="coerce"
        )

        df["transaction_type"] = (
            df["transaction_type"].str.title()
        )

        df = df[df["amount_inr"] > 0]
        df = df.dropna(subset=["transaction_date"])

    # Validate fund performance
    if file.name == "07_scheme_performance.csv":
        df["negative_sharpe_flag"] = df["sharpe_ratio"] < 0

        df["expense_ratio_flag"] = ~df[
            "expense_ratio_pct"
        ].between(0.1, 2.5)

    # Save cleaned dataset
    df.to_csv(processed / file.name, index=False)

    print("\nDataset:", file.name)
    print("Original rows:", before)
    print("Cleaned rows:", len(df))
    print("Removed rows:", before - len(df))
    print("Missing values:", df.isna().sum().sum())
    print("Saved successfully!")

print("\nALL 10 DATASETS PROCESSED!")