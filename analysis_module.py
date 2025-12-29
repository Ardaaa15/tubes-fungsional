from functools import reduce
from preprocessing_module import add_wake_hour
import math

# Closure
def make_scoring_fn(target):
    def score_fn(value):
        try:
            if value is None or (isinstance(value, float) and math.isnan(value)):
                return 0.0
        except:
            pass
        try:
            diff = abs(float(value) - target)
            score = (1 - (diff / target)) * 100
            return max(0.0, round(min(100.0, score), 1))
        except Exception:
            return 0.0
    return score_fn

# Decorator: 
def validate_for_scoring(fn):
    def wrapper(row, *args, **kwargs):
        required = ["Sleep_Hours", "Steps", "Calories_Burned",  "Water_Intake_ml", "Study_Hours", "Mood_Score"]
        for c in required:
            if c not in row:
                raise KeyError(f"Missing column for scoring: {c}")
        return fn(row, *args, **kwargs)
    return wrapper

# HOF 
@validate_for_scoring
def compute_scores(row, targets):
    """
    row: a mapping-like (e.g., pandas Series)
    targets: dict habit -> target_number (habit names must match columns)
    returns list of (habit, score)
    """
    # Fungsi skor closure
    scoring_map = { habit: make_scoring_fn(t) for habit, t in targets.items() }

    # Hitung (habit, skor) dgn map
    items = list(map(lambda h: (h, scoring_map[h](row.get(h, None))), targets.keys()))

    return items

# Rata-rata skor dgn reduce
def average_score(pairs):
    if not pairs:
        return 0.0
    total = reduce(lambda acc, s: acc + s[1], pairs, 0.0)
    return round(total / len(pairs), 1)
