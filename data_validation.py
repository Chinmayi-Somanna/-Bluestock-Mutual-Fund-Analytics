import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent
folder = base / "data" / "raw"

fund = pd.read_csv(folder / "01_fund_master.csv")
nav = pd.read_csv(folder / "02_nav_history.csv")

results = []

results.append("BLUESTOCK DATA QUALITY REPORT")
results.append(f"Total Funds: {len(fund)}")
results.append(f"Total NAV Records: {len(nav)}")

# Explore fund master
for column in ["fund_house", "category", "sub_category", "risk_grade"]:
    if column in fund.columns:
        results.append(f"\n{column.upper()}:")
        results.append(str(fund[column].unique()))

# Validate AMFI codes
fund_codes = set(fund["amfi_code"].dropna().astype(str))
nav_codes = set(nav["amfi_code"].dropna().astype(str))

missing = fund_codes - nav_codes
unknown = nav_codes - fund_codes

results.append(f"\nMissing Fund Codes: {missing}")
results.append(f"Unknown NAV Codes: {unknown}")

if not missing and not unknown:
    results.append("AMFI Code Validation: PASSED")
else:
    results.append("AMFI Code Validation: REVIEW REQUIRED")

# Save report
report = "\n".join(results)

print(report)

(base / "reports").mkdir(exist_ok=True)

(base / "reports" / "data_quality_report.txt").write_text(
    report, encoding="utf-8"
)

print("\nReport saved successfully!")