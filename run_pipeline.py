import subprocess
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

scripts = [
    "data_ingestion.py",
    "data_validation.py",
    "data_cleaning.py",
    "database_setup.py",
    "data_dictionary.py"
]

print("=" * 50)
print("BLUESTOCK MUTUAL FUND ETL PIPELINE")
print("Started:", datetime.now())
print("=" * 50)

for script in scripts:
    script_path = BASE_DIR / script

    if not script_path.exists():
        print(f"ERROR: {script} not found.")
        sys.exit(1)

    print(f"\nRunning: {script}", flush=True)

    try:
        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=BASE_DIR,
            check=True
        )
        print(f"SUCCESS: {script}")

    except subprocess.CalledProcessError:
        print(f"FAILED: {script}")
        sys.exit(1)

print("\n" + "=" * 50)
print("ETL PIPELINE COMPLETED SUCCESSFULLY")
print("Finished:", datetime.now())
print("=" * 50)