-- 1. Display all mutual funds
SELECT *
FROM dim_fund;


-- 2. Find top 10 funds based on 5-year returns
SELECT scheme_name, return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;


-- 3. Average returns by fund category
SELECT category,
       AVG(return_1yr_pct) AS avg_1yr_return,
       AVG(return_3yr_pct) AS avg_3yr_return,
       AVG(return_5yr_pct) AS avg_5yr_return
FROM fact_performance
GROUP BY category;


-- 4. Find funds with high Sharpe ratios
SELECT scheme_name, sharpe_ratio
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;


-- 5. Compare fund house AUM
SELECT fund_house, aum_crore
FROM fact_aum
ORDER BY aum_crore DESC;


-- 6. Display monthly SIP investment trends
SELECT month, sip_inflow_crore
FROM fact_sip_industry
ORDER BY month;


-- 7. Find category-wise investment inflows
SELECT category, SUM(net_inflow_crore) AS total_inflow
FROM fact_category_inflows
GROUP BY category
ORDER BY total_inflow DESC;


-- 8. Find investor transactions by city tier
SELECT city_tier,
       COUNT(*) AS total_transactions,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY city_tier;


-- 9. Find top 10 portfolio holdings
SELECT stock_name, sector, weight_pct
FROM fact_portfolio
ORDER BY weight_pct DESC
LIMIT 10;


-- 10. Compare benchmark index values
SELECT index_name, MAX(close_value) AS latest_close
FROM fact_benchmark
GROUP BY index_name;