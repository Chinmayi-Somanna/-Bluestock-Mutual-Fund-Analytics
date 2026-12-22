import sqlite3
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent

conn = sqlite3.connect(base / "bluestock_mf.db")

sql = (base / "sql" / "queries.sql").read_text(
    encoding="utf-8"
)

queries = sql.split(";")

passed = 0
failed = 0

for i, query in enumerate(queries, 1):

    if not query.strip():
        continue

    print(f"\nQUERY {i}")
    print("=" * 50)

    try:
        result = pd.read_sql_query(query, conn)
        print(result.head(10))
        print("STATUS: PASSED")
        passed += 1

    except Exception as e:
        print("STATUS: FAILED")
        print(e)
        failed += 1

conn.close()

print("\nFINAL RESULT")
print("Passed:", passed)
print("Failed:", failed)
