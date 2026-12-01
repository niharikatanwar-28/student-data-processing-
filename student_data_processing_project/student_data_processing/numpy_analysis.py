import numpy as np

def numpy_statistics(df, columns):
    if df is None or df.empty:
        print("\nNo data available for NumPy analysis.")
        return None
    marks = df[columns].to_numpy(dtype=float)
    print("\n--- NUMPY ANALYSIS ---")
    print("Array shape:", marks.shape)
    print("dtype:", marks.dtype, "| ndim:", marks.ndim, "| size:", marks.size)
    print("Mean by subject:", np.mean(marks, axis=0))
    print("Median by subject:", np.median(marks, axis=0))
    print("Std by subject:", np.std(marks, axis=0).round(2))
    print("Variance by subject:", np.var(marks, axis=0).round(2))
    print("Min by subject:", np.min(marks, axis=0))
    print("Max by subject:", np.max(marks, axis=0))
    print("25th/50th/75th percentiles:", np.percentile(marks, [25, 50, 75]))
    print("Row totals:", marks.sum(axis=1))
    print("Row averages:", marks.mean(axis=1).round(2))
    print("Failing scores (<35):", marks[marks < 35])
    normalised = (marks - marks.min(axis=0)) / np.where(
        marks.max(axis=0) - marks.min(axis=0) == 0,
        1,
        marks.max(axis=0) - marks.min(axis=0)
    )
    print("Min-max normalised array (first 5 rows):\n", normalised[:5].round(3))
    print("Pass/fail by student:", np.where((marks >= 35).all(axis=1), "Pass", "Fail"))
    print("Ranking indexes by total (highest first):", np.argsort(marks.sum(axis=1))[::-1])
    print("Marks after +5 grace, capped at 100:\n", np.clip(marks + 5, 0, 100)[:5])
    return marks
