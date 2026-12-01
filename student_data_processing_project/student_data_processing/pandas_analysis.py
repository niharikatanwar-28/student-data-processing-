import pandas as pd

def assign_grades(df):
    result = df.copy()
    subjects = ["maths", "science", "english"]
    result["total"] = result[subjects].sum(axis=1)
    result["average"] = result[subjects].mean(axis=1).round(2)
    result["percentage"] = (result["total"] / 300 * 100).round(2)
    result["grade"] = pd.cut(
        result["percentage"],
        bins=[0, 35, 50, 60, 70, 80, 90, 101],
        labels=["F", "E", "D", "C", "B", "A", "A+"],
        right=False,
        include_lowest=True
    )
    result["result"] = result[subjects].ge(35).all(axis=1).map(
        {True: "Pass", False: "Fail"}
    )
    return result

def run_pandas_analysis(students, sales, departments):
    print("\n--- PANDAS ANALYSIS ---")
    students = assign_grades(students)
    sales = sales.copy()
    sales["order_date"] = pd.to_datetime(sales["order_date"], errors="coerce")
    sales["revenue"] = sales["quantity"] * sales["unit_price"]

    total_series = pd.Series(
        students["total"].to_numpy(),
        index=students["name"],
        name="total_marks"
    )
    print("\nTotal marks Series:\n", total_series.head().to_string())

    if departments is not None and not departments.empty:
        students = students.merge(departments, on="department", how="left")

    print("\nStudent data info:")
    students.info()
    print("\nTail:\n", students.tail().to_string(index=False))

    print("\nFilter: maths > 80")
    filtered = students.loc[students["maths"] > 80]
    print("Matching records:", len(filtered))
    print(filtered[["student_id", "name", "maths"]].to_string(index=False)
          if not filtered.empty else "No matching records")

    print("\nFilter: CSE AND attendance >= 75")
    filtered = students.loc[
        (students["department"] == "CSE") & (students["attendance_pct"] >= 75)
    ]
    print("Matching records:", len(filtered))
    print(filtered[["student_id", "name", "department", "attendance_pct"]].to_string(index=False)
          if not filtered.empty else "No matching records")

    print("\nFilter using isin (CSE or ECE):")
    print(students.loc[students["department"].isin(["CSE", "ECE"]),
                       ["name", "department"]].to_string(index=False))

    print("\nTop five students:")
    print(students.sort_values("total", ascending=False).head(5)[
        ["name", "total", "percentage", "grade"]].to_string(index=False))
    print("\nBottom five students:")
    print(students.sort_values("total").head(5)[
        ["name", "total", "percentage", "grade"]].to_string(index=False))
    students["rank"] = students["total"].rank(method="min", ascending=False).astype(int)
    print("\nMulti-column sort (department, total descending):")
    print(students.sort_values(["department", "total"], ascending=[True, False])[
        ["name", "department", "total"]].to_string(index=False))

    print("\nDepartment summary:")
    dept_summary = students.groupby("department").agg(
        students=("student_id", "count"),
        average_percentage=("percentage", "mean"),
        min_total=("total", "min"),
        max_total=("total", "max")
    ).round(2)
    print(dept_summary)

    print("\nGender and city summaries:")
    print(students.groupby("gender")["percentage"].mean().round(2))
    print(students.groupby("city")["percentage"].mean().round(2))
    print("\nDepartment and gender cross-tab:")
    print(pd.crosstab(students["department"], students["gender"]))

    print("\nGrade frequency:")
    print(students["grade"].value_counts(sort=False, dropna=False))
    print("\nGrade relative frequency (%):")
    print((students["grade"].value_counts(normalize=True, sort=False) * 100).round(2))
    print("\nDepartment frequency (%):")
    print((students["department"].value_counts(normalize=True) * 100).round(2))
    print("Most frequent department:", students["department"].mode().iloc[0])
    print("\nGrade remarks:", students["grade"].map({
        "A+": "Excellent", "A": "Very good", "B": "Good",
        "C": "Average", "D": "Needs improvement", "E": "Borderline", "F": "Fail"
    }).value_counts())

    print("\nSales by region/category pivot table:")
    print(pd.pivot_table(sales, values="revenue", index="region",
                         columns="category", aggfunc="sum", fill_value=0).round(2))
    print("\nSales by product:")
    print(sales.groupby("product").agg(
        revenue=("revenue", "sum"),
        average_quantity=("quantity", "mean"),
        orders=("order_id", "count")
    ).sort_values("revenue", ascending=False).round(2))
    sales["month"] = sales["order_date"].dt.to_period("M").astype(str)
    print("\nMonthly revenue:")
    print(sales.groupby("month")["revenue"].sum().sort_index().round(2))
    print("\nSales category frequencies:")
    print(sales["category"].value_counts())

    return students, sales, dept_summary
