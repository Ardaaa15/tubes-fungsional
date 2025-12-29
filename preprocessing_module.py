from functools import reduce
import pandas as pd

REQUIRED_COLUMNS = [
    "User_ID", "Date", "Wake_Up_Time",
    "Sleep_Hours", "Steps", "Calories_Burned",
    "Water_Intake_ml", "Study_Hours", "Mood_Score"
]

def check_required_columns(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    return missing

# Immutability
def clean_dataframe(df):
    """
    Pure function: returns a cleaned copy (immutability).
    Removes rows with impossible values and fills minimal defaults where logical.
    """
    df2 = df.copy()

    numeric_cols = ["Sleep_Hours", "Steps", "Calories_Burned", "Water_Intake_ml", "Study_Hours", "Mood_Score"]
    for c in numeric_cols:
        df2[c] = pd.to_numeric(df2[c], errors="coerce")

    # Cleaning Data
    cond = (
        df2["Sleep_Hours"].ge(0) &
        df2["Steps"].ge(0) &
        df2["Calories_Burned"].ge(0) &
        df2["Water_Intake_ml"].gt(0) &
        df2["Study_Hours"].ge(0) &
        df2["Mood_Score"].between(1, 10)
    )
    df_clean = df2[cond.fillna(False)].reset_index(drop=True)
    return df_clean

def wake_hour_from_time_str(s):
    """Ubah 'HH:MM' ke jam integer (pure). None jika invalid."""
    if not s or not isinstance(s, str):
        return None
    try:
        parts = s.split(":")
        return int(parts[0]) % 24
    except:
        return None

def add_wake_hour(df):
    df2 = df.copy()
    df2["Wake_Hour"] = df2["Wake_Up_Time"].apply(wake_hour_from_time_str)
    return df2

# Example simple FP pipeline helper (HOF)
def pipeline(value, functions):
    """Terapkan rangkaian fungsi ke nilai pakai reduce (pure)."""
    return reduce(lambda v, f: f(v), functions, value)
