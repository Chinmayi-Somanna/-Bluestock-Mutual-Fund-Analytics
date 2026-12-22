# Bluestock Mutual Fund Data Dictionary


## 01_fund_master.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| amfi_code | int64 | 0 | Unique mutual fund scheme identification code |
| fund_house | str | 0 | Company managing the mutual fund |
| scheme_name | str | 0 | Name of the mutual fund scheme |
| category | str | 0 | Category of the mutual fund |
| sub_category | str | 0 | Refer to dataset documentation for definition |
| plan | str | 0 | Refer to dataset documentation for definition |
| launch_date | str | 0 | Refer to dataset documentation for definition |
| benchmark | str | 0 | Refer to dataset documentation for definition |
| expense_ratio_pct | float64 | 0 | Annual expense ratio percentage |
| exit_load_pct | float64 | 0 | Refer to dataset documentation for definition |
| min_sip_amount | int64 | 0 | Refer to dataset documentation for definition |
| min_lumpsum_amount | int64 | 0 | Refer to dataset documentation for definition |
| fund_manager | str | 0 | Refer to dataset documentation for definition |
| risk_category | str | 0 | Refer to dataset documentation for definition |
| sebi_category_code | str | 0 | Refer to dataset documentation for definition |

## 02_nav_history.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| amfi_code | int64 | 0 | Unique mutual fund scheme identification code |
| date | str | 0 | Date of the recorded observation |
| nav | float64 | 0 | Net Asset Value of the mutual fund |
| daily_return_pct | float64 | 40 | Refer to dataset documentation for definition |

## 03_aum_by_fund_house.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| date | str | 0 | Date of the recorded observation |
| fund_house | str | 0 | Company managing the mutual fund |
| aum_lakh_crore | float64 | 0 | Refer to dataset documentation for definition |
| aum_crore | int64 | 0 | Refer to dataset documentation for definition |
| num_schemes | int64 | 0 | Refer to dataset documentation for definition |

## 04_monthly_sip_inflows.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| month | str | 0 | Refer to dataset documentation for definition |
| sip_inflow_crore | int64 | 0 | Refer to dataset documentation for definition |
| active_sip_accounts_crore | float64 | 0 | Refer to dataset documentation for definition |
| new_sip_accounts_lakh | float64 | 0 | Refer to dataset documentation for definition |
| sip_aum_lakh_crore | float64 | 0 | Refer to dataset documentation for definition |
| yoy_growth_pct | float64 | 12 | Refer to dataset documentation for definition |

## 05_category_inflows.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| month | str | 0 | Refer to dataset documentation for definition |
| category | str | 0 | Category of the mutual fund |
| net_inflow_crore | float64 | 0 | Refer to dataset documentation for definition |

## 06_industry_folio_count.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| month | str | 0 | Refer to dataset documentation for definition |
| total_folios_crore | float64 | 0 | Refer to dataset documentation for definition |
| equity_folios_crore | float64 | 0 | Refer to dataset documentation for definition |
| debt_folios_crore | float64 | 0 | Refer to dataset documentation for definition |
| hybrid_folios_crore | float64 | 0 | Refer to dataset documentation for definition |
| others_folios_crore | float64 | 0 | Refer to dataset documentation for definition |

## 07_scheme_performance.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| amfi_code | int64 | 0 | Unique mutual fund scheme identification code |
| scheme_name | str | 0 | Name of the mutual fund scheme |
| fund_house | str | 0 | Company managing the mutual fund |
| category | str | 0 | Category of the mutual fund |
| plan | str | 0 | Refer to dataset documentation for definition |
| return_1yr_pct | float64 | 0 | Refer to dataset documentation for definition |
| return_3yr_pct | float64 | 0 | Refer to dataset documentation for definition |
| return_5yr_pct | float64 | 0 | Refer to dataset documentation for definition |
| benchmark_3yr_pct | float64 | 0 | Refer to dataset documentation for definition |
| alpha | float64 | 0 | Refer to dataset documentation for definition |
| beta | float64 | 0 | Refer to dataset documentation for definition |
| sharpe_ratio | float64 | 0 | Risk-adjusted return measurement |
| sortino_ratio | float64 | 0 | Refer to dataset documentation for definition |
| std_dev_ann_pct | float64 | 0 | Refer to dataset documentation for definition |
| max_drawdown_pct | float64 | 0 | Refer to dataset documentation for definition |
| aum_crore | int64 | 0 | Refer to dataset documentation for definition |
| expense_ratio_pct | float64 | 0 | Annual expense ratio percentage |
| morningstar_rating | int64 | 0 | Refer to dataset documentation for definition |
| risk_grade | str | 0 | Refer to dataset documentation for definition |
| negative_sharpe_flag | bool | 0 | Refer to dataset documentation for definition |
| expense_ratio_flag | bool | 0 | Refer to dataset documentation for definition |

## 08_investor_transactions.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| investor_id | str | 0 | Refer to dataset documentation for definition |
| transaction_date | str | 0 | Refer to dataset documentation for definition |
| amfi_code | int64 | 0 | Unique mutual fund scheme identification code |
| transaction_type | str | 0 | Type of investor transaction |
| amount_inr | int64 | 0 | Transaction amount in Indian Rupees |
| state | str | 0 | Refer to dataset documentation for definition |
| city | str | 0 | Refer to dataset documentation for definition |
| city_tier | str | 0 | Refer to dataset documentation for definition |
| age_group | str | 0 | Refer to dataset documentation for definition |
| gender | str | 0 | Refer to dataset documentation for definition |
| annual_income_lakh | float64 | 0 | Refer to dataset documentation for definition |
| payment_mode | str | 0 | Refer to dataset documentation for definition |
| kyc_status | str | 0 | Refer to dataset documentation for definition |

## 09_portfolio_holdings.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| amfi_code | int64 | 0 | Unique mutual fund scheme identification code |
| stock_symbol | str | 0 | Refer to dataset documentation for definition |
| stock_name | str | 0 | Refer to dataset documentation for definition |
| sector | str | 0 | Refer to dataset documentation for definition |
| weight_pct | float64 | 0 | Percentage allocation in portfolio |
| market_value_cr | float64 | 0 | Refer to dataset documentation for definition |
| current_price_inr | float64 | 0 | Refer to dataset documentation for definition |
| portfolio_date | str | 0 | Refer to dataset documentation for definition |

## 10_benchmark_indices.csv

| Column | Data Type | Missing Values | Description |
|---|---|---:|---|
| date | str | 0 | Date of the recorded observation |
| index_name | str | 0 | Refer to dataset documentation for definition |
| close_value | float64 | 0 | Refer to dataset documentation for definition |
