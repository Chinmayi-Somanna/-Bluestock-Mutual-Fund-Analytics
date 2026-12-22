import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent
folder = base / "data" / "processed"
reports = base / "reports"

reports.mkdir(exist_ok=True)

descriptions = {
    "amfi_code": "Unique mutual fund scheme identification code",
    "scheme_name": "Name of the mutual fund scheme",
    "fund_house": "Company managing the mutual fund",
    "category": "Category of the mutual fund",
    "date": "Date of the recorded observation",
    "nav": "Net Asset Value of the mutual fund",
    "amount_inr": "Transaction amount in Indian Rupees",
    "transaction_type": "Type of investor transaction",
    "expense_ratio_pct": "Annual expense ratio percentage",
    "sharpe_ratio": "Risk-adjusted return measurement",
    "weight_pct": "Percentage allocation in portfolio",
}

dictionary = []

for file in sorted(folder.glob("*.csv")):

    df = pd.read_csv(file)

    for column in df.columns:

        dictionary.append({
            "Dataset": file.name,
            "Column": column,
            "Data_Type": str(df[column].dtype),
            "Missing_Values": int(df[column].isna().sum()),
            "Description": descriptions.get(
                column,
                "Refer to dataset documentation for definition"
            )
        })

result = pd.DataFrame(dictionary)

result.to_csv(
    reports / "data_dictionary.csv",
    index=False
)

with open(
    reports / "data_dictionary.md",
    "w",
    encoding="utf-8"
) as f:

    f.write("# Bluestock Mutual Fund Data Dictionary\n\n")

    for dataset in result["Dataset"].unique():

        f.write(f"\n## {dataset}\n\n")
        f.write("| Column | Data Type | Missing Values | Description |\n")
        f.write("|---|---|---:|---|\n")

        subset = result[result["Dataset"] == dataset]

        for _, row in subset.iterrows():

            f.write(
                f"| {row['Column']} | {row['Data_Type']} | "
                f"{row['Missing_Values']} | {row['Description']} |\n"
            )

print("DATA DICTIONARY CREATED SUCCESSFULLY!")
print("Total datasets:", result["Dataset"].nunique())
print("Total columns:", len(result))
print("Saved inside reports folder.")