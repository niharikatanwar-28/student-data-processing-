"""CSV loading and dataset inspection utilities."""
from pathlib import Path
import pandas as pd

def load_csv(path):
    path = Path(path)
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except pd.errors.EmptyDataError:
        print(f"File is empty: {path}")
        return None
    except (OSError, pd.errors.ParserError) as exc:
        print(f"Could not read {path}: {exc}")
        return None
    return df

def build_dataframe(records):
    return pd.DataFrame(records)

def show_overview(df, title):
    print(f"\n--- {title} DATA OVERVIEW ---")
    if df is None or df.empty:
        print("No data available.")
        return
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print("\nData types:\n", df.dtypes.to_string())
    print("\nFirst five rows:\n", df.head().to_string(index=False))
    print("\nDescription:\n", df.describe(include="all").to_string())
