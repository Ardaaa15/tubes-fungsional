import pandas as pd
import os

DEFAULT_COLUMNS = [
    "User_ID", "Date", "Wake_Up_Time",
    "Sleep_Hours", "Steps", "Calories_Burned",
    "Water_Intake_ml", "Study_Hours", "Mood_Score"
]
DEFAULT_PATH = "habit_history.csv"

def ensure_df_columns(df):
    df2 = df.copy()
    for c in DEFAULT_COLUMNS:
        if c not in df2.columns:
            df2[c] = pd.NA
    # urutan kolom
    return df2[DEFAULT_COLUMNS]

def load_history(path=DEFAULT_PATH):
    """Pure-ish: returns DataFrame (copy) even if file missing."""
    if not os.path.exists(path):
        return pd.DataFrame(columns=DEFAULT_COLUMNS)
    df = pd.read_csv(path)
    df = ensure_df_columns(df)
    return df.copy()

def save_history(df, path=DEFAULT_PATH):
    """Save a copy of df to disk (do not mutate given df)."""
    df2 = ensure_df_columns(df)
    df2.to_csv(path, index=False)
    return path
