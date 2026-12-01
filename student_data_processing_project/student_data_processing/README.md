# Student Data Processing & Reporting System

A console-based Python 3 project using Pandas and NumPy. It loads student and sales CSV files, cleans data, demonstrates Python collections, performs numerical and tabular analysis, and writes three reports.

## Requirements
- Python 3.8+
- NumPy
- Pandas

Install:
```bash
python -m pip install numpy pandas
```

## Run
Open a terminal in this folder and run:
```bash
python main.py
```

## Folder structure
- `main.py`: runs the full pipeline
- `data_loader.py`: CSV loading and overview
- `data_cleaning.py`: validation, duplicate removal and missing-value treatment
- `collections_ops.py`: list, tuple, set and dictionary examples
- `numpy_analysis.py`: NumPy statistics and vectorised calculations
- `pandas_analysis.py`: filtering, sorting, grouping, frequency and pivot analysis
- `reports.py`: creates text and CSV reports
- `data/`: input CSV files
- `output/`: generated reports and analysis CSVs
- `tests/`: basic automated tests and test log

## Cleaning choices
Numeric missing values are filled with the median by default. Text missing values become `Unknown`. Exact duplicate rows and duplicate IDs are removed, keeping the first occurrence. The source CSV files are not modified.

## Generated outputs
- `output/student_report.txt`
- `output/sales_report.txt`
- `output/data_quality_report.txt`
- `output/student_analysis.csv`
- `output/sales_analysis.csv`

## Notes
This is a learning/sample implementation. If your instructor supplies different datasets or grading rules, update the CSV files and configuration in `main.py` / `pandas_analysis.py` to match those exact rules.
