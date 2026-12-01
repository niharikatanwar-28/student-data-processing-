import pandas as pd

def missing_report(df):

    if df is None:
        return pd.Series(dtype="int64")
    return df.isna().sum()

def clean_data(df, id_column, numeric_columns, text_columns,
               num_strategy="median", text_strategy="unknown",
               valid_ranges=None):

    if df is None:
        return None, {}
    cleaned = df.copy(deep=True)
    before = len(cleaned)
    missing_before = missing_report(cleaned).to_dict()

    for col in text_columns:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype("string").str.strip()
            cleaned[col] = cleaned[col].replace("", pd.NA)

    invalid_count = 0
    for col in numeric_columns:
        if col in cleaned.columns:
            cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")
            if valid_ranges and col in valid_ranges:
                low, high = valid_ranges[col]
                invalid = cleaned[col].notna() & ~cleaned[col].between(low, high)
                invalid_count += int(invalid.sum())
                cleaned.loc[invalid, col] = pd.NA

    exact_duplicates = int(cleaned.duplicated().sum())
    cleaned = cleaned.drop_duplicates(keep="first")

    duplicate_ids = 0
    if id_column in cleaned.columns:
        duplicate_ids = int(cleaned.duplicated(subset=[id_column]).sum())
        cleaned = cleaned.drop_duplicates(subset=[id_column], keep="first")

    filled_numeric = 0
    for col in numeric_columns:
        if col not in cleaned.columns:
            continue
        count = int(cleaned[col].isna().sum())
        if count:
            if num_strategy == "mean":
                fill_value = cleaned[col].mean()
            elif num_strategy == "zero":
                fill_value = 0
            else:
                fill_value = cleaned[col].median()
            if pd.isna(fill_value):
                fill_value = 0
            cleaned[col] = cleaned[col].fillna(fill_value)
            filled_numeric += count

    filled_text = 0
    for col in text_columns:
        if col not in cleaned.columns:
            continue
        count = int(cleaned[col].isna().sum())
        if count:
            if text_strategy == "drop":
                cleaned = cleaned.dropna(subset=[col])
            else:
                cleaned[col] = cleaned[col].fillna("Unknown")
            filled_text += count if text_strategy != "drop" else 0

    summary = {
        "rows_before": before,
        "exact_duplicates_removed": exact_duplicates,
        "duplicate_ids_removed": duplicate_ids,
        "invalid_values_flagged": invalid_count,
        "missing_before": missing_before,
        "numeric_values_filled": filled_numeric,
        "text_values_filled": filled_text,
        "rows_after": len(cleaned),
        "numeric_strategy": num_strategy,
        "text_strategy": text_strategy,
    }
    return cleaned.reset_index(drop=True), summary

def print_cleaning_summary(summary, title):

    print(f"\n--- {title} CLEANING SUMMARY ---")
    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title():30}: {value}")
