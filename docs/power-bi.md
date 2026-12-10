# Power BI implementation guide

Run analysis.py and import output/financials.csv. Set month to date (append -01), department to text and monetary columns to whole numbers. Create these measures:

```dax
Actual Revenue = SUM(financials[actual_revenue])
Actual Expense = SUM(financials[actual_expense])
Actual Profit = [Actual Revenue] - [Actual Expense]
Budget Profit = SUM(financials[budget_revenue]) - SUM(financials[budget_expense])
Profit Variance = [Actual Profit] - [Budget Profit]
Margin = DIVIDE([Actual Profit], [Actual Revenue])
```

Use KPI cards, department variance bars, monthly profit trend and month/department slicers. Format margin as percentage and amounts as USD. Reconcile annual totals against department_summary.csv. This guide requires Power BI Desktop to create the native report.
