CREATE INDEX IF NOT EXISTS idx_fund_code
ON dim_fund(amfi_code);

CREATE INDEX IF NOT EXISTS idx_nav_code
ON fact_nav(amfi_code);

CREATE INDEX IF NOT EXISTS idx_performance_code
ON fact_performance(amfi_code);

CREATE INDEX IF NOT EXISTS idx_transactions_code
ON fact_transactions(amfi_code);

CREATE INDEX IF NOT EXISTS idx_portfolio_code
ON fact_portfolio(amfi_code);

CREATE INDEX IF NOT EXISTS idx_nav_date
ON fact_nav(date);
