"""Generate console and text-file reports."""
from datetime import date
from pathlib import Path
import pandas as pd

def student_report(df, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "=" * 64,
        f"STUDENT PERFORMANCE REPORT ({date.today().isoformat()})",
        "=" * 64
    ]
    if df is None or df.empty:
        lines.append("No data available.")
    else:
        lines += [
            f"Total students analysed : {len(df)}",
            f"Overall average         : {df['percentage'].mean():.2f}%",
            f"Pass / Fail             : {(df['result'] == 'Pass').sum()} / {(df['result'] == 'Fail').sum()}",
        ]
        highest = df.loc[df["percentage"].idxmax()]
        lowest = df.loc[df["percentage"].idxmin()]
        lines.append(f"Highest / Lowest        : {highest['percentage']:.2f}% ({highest['name']}) / {lowest['percentage']:.2f}% ({lowest['name']})")
        lines += ["", "-- DEPARTMENT SUMMARY --",
                  df.groupby("department")["percentage"].agg(["count", "mean"]).round(2).to_string()]
        lines += ["", "-- TOP 5 STUDENTS --",
                  df.sort_values("percentage", ascending=False)[
                      ["name", "percentage", "grade"]].head(5).to_string(index=False)]
        lines += ["", "-- BOTTOM 5 STUDENTS --",
                  df.sort_values("percentage")[["name", "percentage", "grade"]].head(5).to_string(index=False)]
        concerns = df.loc[df["attendance_pct"] < 75,
                          ["name", "attendance_pct", "city"]]
        lines += ["", "-- ATTENDANCE CONCERNS (<75%) --",
                  concerns.to_string(index=False) if not concerns.empty else "None"]
        best_dept = df.groupby("department")["percentage"].mean().idxmax()
        lines += ["", "-- INSIGHTS --",
                  f"* {best_dept} has the highest department average ({df.groupby('department')['percentage'].mean().max():.2f}%)."]
    report = "\n".join(lines)
    print("\n" + report)
    (output_dir / "student_report.txt").write_text(report, encoding="utf-8")
    if df is not None:
        df.to_csv(output_dir / "student_analysis.csv", index=False)

def sales_report(df, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    lines = ["=" * 20 + " SALES SUMMARY REPORT " + "=" * 20]
    if df is None or df.empty:
        lines.append("No data available.")
    else:
        revenue = df["revenue"].sum()
        lines += [
            f"Total orders        : {len(df)}",
            f"Total revenue       : {revenue:,.2f}",
            f"Average order value : {df['revenue'].mean():,.2f}",
            "",
            "Revenue by Region:",
            df.groupby("region")["revenue"].sum().round(2).to_string(),
            "",
            "Revenue by Category:",
            df.groupby("category")["revenue"].sum().round(2).to_string(),
        ]
        products = df.groupby("product")["revenue"].sum().sort_values()
        lines += ["", f"Worst product : {products.index[0]} ({products.iloc[0]:,.2f})",
                  f"Best product  : {products.index[-1]} ({products.iloc[-1]:,.2f})"]
        monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
        if not monthly.empty:
            lines.append(f"Best month    : {monthly.idxmax()}")
    report = "\n".join(lines)
    print("\n" + report)
    (output_dir / "sales_report.txt").write_text(report, encoding="utf-8")
    if df is not None:
        df.to_csv(output_dir / "sales_analysis.csv", index=False)

def data_quality_report(student_summary, sales_summary, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report = ["=" * 20 + " DATA QUALITY REPORT " + "=" * 20]
    for title, summary in [("STUDENTS", student_summary), ("SALES", sales_summary)]:
        report.append(f"\n{title}")
        for key, value in summary.items():
            report.append(f"{key.replace('_', ' ').title():30}: {value}")
    content = "\n".join(report)
    print("\n" + content)
    (output_dir / "data_quality_report.txt").write_text(content, encoding="utf-8")
