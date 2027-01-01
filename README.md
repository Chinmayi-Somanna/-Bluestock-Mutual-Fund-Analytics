## Installation and Setup

### Requirements
- Python 3.10+
- VS Code
- Power BI Desktop
- Git

### Step 1: Clone Repository
git clone <your-github-repository-url>

### Step 2: Navigate to Project
cd Bluestock_Mutual_Fund_Analytics

### Step 3: Create Virtual Environment
python -m venv .venv

### Step 4: Activate Environment (Windows)
.venv\Scripts\activate

### Step 5: Install Dependencies
pip install pandas numpy matplotlib seaborn jupyter

### Step 6: Run Master ETL Pipeline
python run_pipeline.py

## Dashboard

Open Bluestock_Mutual_Fund_Dashboard.pbix
using Power BI Desktop.

## Project Reports

The reports folder contains:
- Final_Report.pdf
- Bluestock_MF_Presentation.pptx
- Fund performance reports
- Risk analysis reports
- Investor analytics reports

## Execution Status

- ETL pipeline: Successfully executed
- SQL tests: 10 passed, 0 failed
- Database: Created successfully
- Analytics: Implemented
- Dashboard: Developed