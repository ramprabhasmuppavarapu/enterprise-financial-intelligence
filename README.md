# Enterprise Financial Intelligence

![Project banner](assets/banner.svg)

Independent portfolio case study using synthetic financial data for a fictional company.

## Business decision
Identify departments driving unfavorable operating-profit variance and prioritize management review.

## Quick start
Python 3.10+; no external dependencies for the core pipeline.

```bash
python analysis.py
python -m unittest discover -s tests
```
Open `output/dashboard.html` after running the pipeline.

## Deliverables
- 48 monthly department-level financial records generated deterministically
- SQLite reporting mart and SQL queries
- Budget versus actual HTML dashboard and CSV exports
- [Business requirements](docs/requirements.md)
- [Power BI implementation guide](docs/power-bi.md)
- [Management decision framework](docs/decision-memo.md)
- Automated reconciliation tests and GitHub Actions CI

## Architecture
Synthetic source → SQLite validation and aggregation → CSV reporting → HTML dashboard / Power BI

## Definitions
Operating profit = revenue minus operating expenses. Profit variance = actual profit minus budget profit. Positive variance is favorable. Margin = profit divided by revenue.

## Limitations
No cash flow, balance sheet, tax, financing or validated forecast. Power BI documentation is not a native PBIX report. All results are illustrative.


## Project governance and documentation

- [Business and functional requirements, technical design, SOP and UAT](docs/portfolio-standard.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Change history](CHANGELOG.md)

Documentation is maintained alongside the implementation. Unverified execution and acceptance checks are explicitly marked in the project documentation.
