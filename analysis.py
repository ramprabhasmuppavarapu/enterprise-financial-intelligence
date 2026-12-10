import csv
import sqlite3
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
DEPARTMENTS = {"Sales": (180000, 115000), "Services": (140000, 95000), "Digital": (110000, 70000), "Operations": (90000, 65000)}

def generate():
    rows = []
    for month in range(1, 13):
        for i, (dept, (rev, cost)) in enumerate(DEPARTMENTS.items()):
            br = rev + month * 1000
            bc = cost + month * 500
            ar = br + ((month * 7 + i * 3) % 13 - 6) * 2000
            ac = bc + ((month * 3 + i * 5) % 11 - 4) * 1500
            rows.append((f"2025-{month:02d}", dept, br, bc, ar, ac))
    return rows

def summarize(rows):
    with sqlite3.connect(":memory:") as db:
        db.executescript((ROOT / "sql/schema.sql").read_text())
        db.executemany("INSERT INTO financials VALUES (?,?,?,?,?,?)", rows)
        return db.execute((ROOT / "sql/report.sql").read_text()).fetchall()

def write_csv(path, headers, rows):
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)

def main():
    rows = generate()
    report = summarize(rows)
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    write_csv(out / "financials.csv", ["month","department","budget_revenue","budget_expense","actual_revenue","actual_expense"], rows)
    headers = ["department","budget_profit","actual_profit","profit_variance","actual_revenue","margin_pct"]
    write_csv(out / "department_summary.csv", headers, report)
    total = sum(r[3] for r in report)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in r) + "</tr>" for r in report)
    head = "".join(f"<th>{h.replace('_',' ').title()}</th>" for h in headers)
    (out / "dashboard.html").write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Financial Intelligence</title><style>body{{background:#080f20;color:#f8fafc;font:16px system-ui;padding:32px}}h1{{color:#38bdf8}}table{{border-collapse:collapse;width:100%}}td,th{{padding:12px;border-bottom:1px solid #334155;text-align:right}}td:first-child,th:first-child{{text-align:left}}.wrap{{overflow:auto}}.kpi{{font-size:32px;color:#38bdf8}}</style><h1>Enterprise Financial Intelligence</h1><p>Synthetic data · FY2025 · USD</p><p>Total operating profit variance</p><div class="kpi">${total:,.0f}</div><div class="wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div><p>Positive profit variance is favorable. Margin is expressed as a percentage.</p></html>""", encoding="utf-8")
    print(f"Generated {len(rows)} records and {len(report)} department summaries.")

if __name__ == "__main__":
    main()
