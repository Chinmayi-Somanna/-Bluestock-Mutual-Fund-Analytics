import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent

funds = pd.read_csv(
    root / "data/processed/07_scheme_performance.csv"
)

def recommend_funds(risk):

    selected = funds[
        funds["risk_grade"].astype(str).str.strip().str.lower()
        == risk.strip().lower()
    ]

    return selected.sort_values(
        "sharpe_ratio", ascending=False
    ).head(3)[
        ["scheme_name", "risk_grade", "sharpe_ratio"]
    ]

print("MUTUAL FUND RECOMMENDER")

print("\nAvailable risk categories:")
print(funds["risk_grade"].unique())

risk = input("\nEnter your risk category: ")

result = recommend_funds(risk)

if result.empty:
    print("No matching funds found.")
else:
    print("\nTop 3 Recommended Funds:")
    print(result.to_string(index=False))