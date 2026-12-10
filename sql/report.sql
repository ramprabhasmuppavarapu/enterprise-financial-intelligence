SELECT department,
SUM(budget_revenue-budget_expense) AS budget_profit,
SUM(actual_revenue-actual_expense) AS actual_profit,
SUM(actual_revenue-actual_expense-budget_revenue+budget_expense) AS profit_variance,
SUM(actual_revenue) AS actual_revenue,
ROUND(100.0*SUM(actual_revenue-actual_expense)/NULLIF(SUM(actual_revenue),0),2) AS margin_pct
FROM financials GROUP BY department ORDER BY profit_variance;