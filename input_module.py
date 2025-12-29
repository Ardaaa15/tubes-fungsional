import pandas as pd
from datetime import datetime

def clean_num(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    s = str(value).strip()
    if s == "":
        return None
    cleaned = ''.join(ch for ch in s if ch.isdigit() or ch in ['.', ','])
    cleaned = cleaned.replace(",", ".")
    try:
        return float(cleaned)
    except:
        return None

def clean_time(value):
    """Normalkan waktu bangun; format H:MM/HH:MM → 'HH:MM' atau None"""
    if not value:
        return None
    s = str(value).strip()
    try:
        dt = datetime.fromisoformat(s)
        return dt.time().strftime("%H:%M")
    except:
        pass
    if ":" in s:
        parts = s.split(":")
        try:
            h = int(parts[0]) % 24
            m = int(parts[1]) % 60
            return f"{h:02d}:{m:02d}"
        except:
            return None
        
    if len(s) in (3,4) and s.isdigit():
        if len(s) == 3:
            h = int(s[0])
            m = int(s[1:])
        else:
            h = int(s[:2])
            m = int(s[2:])
        h %= 24; m %= 60
        return f"{h:02d}:{m:02d}"
    return None

def make_row_from_input(user_id, date_str, wake_up_time, sleep_hours,
                        steps, calories, water_ml, study_hours, mood):
    """Kembalikan DataFrame 1 baris dengan field bersih/ternormalisasi"""
    try:
        date = datetime.fromisoformat(date_str).date().isoformat()
    except:
        # accept as-is (but normalized string)
        date = date_str

    row = {
        "User_ID": str(user_id),
        "Date": date,
        "Wake_Up_Time": clean_time(wake_up_time),
        "Sleep_Hours": clean_num(sleep_hours),
        "Steps": clean_num(steps),
        "Calories_Burned": clean_num(calories),
        "Water_Intake_ml": clean_num(water_ml),
        "Study_Hours": clean_num(study_hours),
        "Mood_Score": clean_num(mood)
    }
    return pd.DataFrame([row])
