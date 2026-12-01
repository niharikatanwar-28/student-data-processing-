"""Small automated checks for important project requirements."""
import sys
import unittest
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data_cleaning import clean_data
from pandas_analysis import assign_grades
from data_loader import build_dataframe, load_csv

class ProjectTests(unittest.TestCase):
    def test_dataframe_from_records(self):
        self.assertEqual(len(build_dataframe([{"a": 1}])), 1)

    def test_duplicate_and_missing_cleaning(self):
        df = pd.DataFrame({"id":[1,1,2], "mark":[80,None,60], "name":["A","A","B"]})
        clean, summary = clean_data(df, "id", ["mark"], ["name"])
        self.assertEqual(len(clean), 2)
        self.assertFalse(clean["mark"].isna().any())
        self.assertEqual(summary["duplicate_ids_removed"], 1)

    def test_invalid_marks_become_missing_then_filled(self):
        df = pd.DataFrame({"id":[1,2], "mark":[105,50], "name":["A","B"]})
        clean, summary = clean_data(df, "id", ["mark"], ["name"],
                                   valid_ranges={"mark":(0,100)})
        self.assertEqual(summary["invalid_values_flagged"], 1)
        self.assertTrue(clean["mark"].between(0,100).all())

    def test_numpy_worked_example(self):
        a = np.array([[80,70,60],[90,85,75]])
        self.assertEqual(a.sum(axis=1).tolist(), [210,250])
        self.assertEqual(a.mean(axis=0).tolist(), [85.0,77.5,67.5])

    def test_grade_boundaries(self):
        df = pd.DataFrame({"maths":[90,35,34],"science":[90,35,34],"english":[90,35,34]})
        graded = assign_grades(df)
        self.assertEqual(graded["grade"].astype(str).tolist(), ["A+","E","F"])

    def test_missing_file_is_handled(self):
        self.assertIsNone(load_csv(ROOT / "data" / "not_a_real_file.csv"))

if __name__ == "__main__":
    unittest.main()
