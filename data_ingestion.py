import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent / "data" / "raw"

files = sorted(folder.glob("*.csv"))

print("BLUESTOCK MUTUAL FUND ANALYTICS")
print("Total CSV files:", len(files))

for file in files:

    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print("Dataset:", file.name)
    print("=" * 60)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

print("\nData Ingestion Completed!")