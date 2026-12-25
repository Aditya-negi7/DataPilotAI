import pandas as pd
from pathlib import Path

def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print("CSV file loaded successfully!")
        return df

    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None

    except Exception as e:
        print(f"Error while loading CSV: {e}")
        return None

def get_dataset_summary(df):
    if df is None:
        return None

    summary = {
        "total_records": df.shape[0],
        "total_columns": df.shape[1],
        "columns": list(df.columns),
        "data_types": df.dtypes.astype(str).to_dict()
    }

    return summary

def get_missing_values(df):
    if df is None:
        return None

    missing_values = df.isnull().sum()
    return missing_values

def get_missing_percentage(df):
    if df is None:
        return None

    missing_values = df.isnull().sum()
    missing_percentage = (missing_values / len(df)) * 100

    return missing_percentage.round(2)

def get_duplicate_count(df):
    if df is None:
        return None

    return df.duplicated().sum()

def get_unique_values(df):
    if df is None:
        return None

    return df.nunique()

def get_memory_usage(df):
    if df is None:
        return None
    memory_kb = df.memory_usage(deep=True).sum() / 1024
    return round(memory_kb, 2)

def filter_by_country(df,country):
    if df is None:
        return None

    filtered_df = df[
        df["country"].astype("string").str.strip().str.lower()
        == country.strip().lower()
    ]

    return filtered_df

def save_csv(df, output_path):
    if df is None:
        print("Error: No data available to save.")
        return

    try:
        df.to_csv(output_path, index=False)
        print(f"File saved successfully at: {output_path}")

    except Exception as e:
        print(f"Error while saving CSV: {e}")