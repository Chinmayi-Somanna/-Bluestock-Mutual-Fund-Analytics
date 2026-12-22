import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent

db = base / "bluestock_mf.db"
schema = base / "sql" / "schema.sql"

conn = sqlite3.connect(db)

with open(schema, "r", encoding="utf-8") as file:
    conn.executescript(file.read())

conn.commit()
conn.close()

print("SQL INDEXES CREATED SUCCESSFULLY!")