"""Entry point for the Student and Business Data Processing System."""
from pathlib import Path
from data_loader import load_csv, show_overview, build_dataframe
from data_cleaning import clean_data, print_cleaning_summary
from collections_ops import collection_demo
from numpy_analysis import numpy_statistics
from pandas_analysis import run_pandas_analysis
from reports import student_report, sales_report, data_quality_report

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

def main():

    students_raw = load_csv(DATA_DIR / "students.csv")
    sales_raw = load_csv(DATA_DIR / "sales.csv")
    departments = load_csv(DATA_DIR / "departments.csv")

    if students_raw is None or sales_raw is None or departments is None:
        print("One or more input files could not be loaded. Check the data folder.")
        return

    show_overview(students_raw, "STUDENT")
    show_overview(sales_raw, "SALES")

    example_df = build_dataframe([
        {"student_id": 999, "name": "Demo Student", "department": "CSE"},
        {"student_id": 1000, "name": "Sample Student", "department": "ECE"}
    ])
    print("\nDataFrame built from list of dictionaries:\n", example_df.to_string(index=False))

    students, student_quality = clean_data(
        students_raw, "student_id",
        ["maths", "science", "english", "attendance_pct"],
        ["name", "department", "gender", "city"],
        num_strategy="median",
        text_strategy="unknown",
        valid_ranges={"maths": (0, 100), "science": (0, 100),
                      "english": (0, 100), "attendance_pct": (0, 100)}
    )
    sales, sales_quality = clean_data(
        sales_raw, "order_id",
        ["quantity", "unit_price"],
        ["product", "category", "region", "order_date"],
        num_strategy="median",
        text_strategy="unknown",
        valid_ranges={"quantity": (0, None), "unit_price": (0, None)}
    )
    print_cleaning_summary(student_quality, "STUDENT")
    print_cleaning_summary(sales_quality, "SALES")

    students_for_collections = students.copy()
    students_for_collections["total"] = students_for_collections[
        ["maths", "science", "english"]].sum(axis=1)
    collection_demo(students_for_collections)
    numpy_statistics(students, ["maths", "science", "english"])

    students_final, sales_final, _ = run_pandas_analysis(
        students, sales, departments
    )

    student_report(students_final, OUTPUT_DIR)
    sales_report(sales_final, OUTPUT_DIR)
    data_quality_report(student_quality, sales_quality, OUTPUT_DIR)
    print(f"\nAll reports have been saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
