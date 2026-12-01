"""Examples of Python list, tuple, set and dictionary processing."""
from collections import Counter

SUBJECTS = ("maths", "science", "english")  # tuple: fixed subject names
GRADE_BANDS = ("F", "E", "D", "C", "B", "A", "A+")  # tuple constant

def count_frequency(items):
    """Count values using a dictionary."""
    return dict(Counter(items))

def unique_values(records, key):
    """Return unique values from a list of dictionaries."""
    return {record.get(key) for record in records if record.get(key) is not None}

def collection_demo(df):
    """Demonstrate collections using student records."""
    records = df.to_dict(orient="records")  # list of dictionaries
    departments = unique_values(records, "department")
    cities = unique_values(records, "city")
    department_counts = count_frequency([r["department"] for r in records])

    cse_ids = {r["student_id"] for r in records if r["department"] == "CSE"}
    high_attendance_ids = {r["student_id"] for r in records if r["attendance_pct"] > 75}
    both = cse_ids.intersection(high_attendance_ids)
    either = cse_ids.union(high_attendance_ids)
    only_cse = cse_ids.difference(high_attendance_ids)

    sorted_records = sorted(
        records,
        key=lambda r: r["total"],
        reverse=True
    )
    print("\n--- PYTHON COLLECTIONS ---")
    print("Subjects tuple:", SUBJECTS)
    print("Unique departments:", departments)
    print("Unique cities:", cities)
    print("Department frequency dictionary:", department_counts)
    print("CSE AND attendance > 75 (intersection):", both)
    print("CSE OR attendance > 75 (union):", either)
    print("CSE but NOT attendance > 75 (difference):", only_cse)
    print("Top three records (sorted list of dictionaries):")
    for record in sorted_records[:3]:
        print(record["name"], record["total"])
    return records
