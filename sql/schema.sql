CREATE TABLE financials (
month TEXT NOT NULL, department TEXT NOT NULL,
budget_revenue INTEGER NOT NULL CHECK(budget_revenue >= 0),
budget_expense INTEGER NOT NULL CHECK(budget_expense >= 0),
actual_revenue INTEGER NOT NULL CHECK(actual_revenue >= 0),
actual_expense INTEGER NOT NULL CHECK(actual_expense >= 0),
PRIMARY KEY(month,department)
);