import matplotlib.pyplot as plt
import pandas as pd
import os

def generate_stack_visual(csv_path, user, outpath):
    """
    Membuat visualisasi stacked (1 input = 1 chart),
    dengan 5 bar (Sleep_Hours,Steps,Water_Intake_ml,Study_Hours,Mood_Score) dalam 1 plot per input.
    """

    df = pd.read_csv(csv_path)

    #urutan habit
    habits = ["Sleep_Hours", "Steps", "Calories_Burned","Water_Intake_ml", "Study_Hours", "Mood_Score"]

    # Pivot CSV 1 baris = 1 input
    pivot_df = df.pivot_table(
        index="Date",
        columns="Habit",
        values="Score (%)",
        aggfunc="first"
    ).reset_index()
    for h in habits:
        if h not in pivot_df.columns:
            pivot_df[h] = 0

    # Urutkan kolom: Date + habits
    pivot_df = pivot_df[["Date"] + habits]

    n = len(pivot_df)

    # Sesuaikan tinggi grafik otomatis
    fig, axes = plt.subplots(n, 1, figsize=(10, max(4, n * 4)))
    if n == 1:
        axes = [axes]

    fig.suptitle(f"Habit Score Progress — User {user}", fontsize=16, fontweight="bold", y=1.01)

    for idx, row in pivot_df.iterrows():
        ax = axes[idx]
        values = [row[h] for h in habits]

        bars = ax.bar(habits, values)

        ax.set_ylim(0, 100)
        ax.set_ylabel("Score (%)")
        ax.set_title(f"Input #{idx+1} — {row['Date']}", fontsize=11)

        # angka di atas bar
        for bar, val in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width()/2, val + 2, f"{val:.1f}%", 
                    ha='center', va='bottom', fontsize=8)

        ax.grid(axis='y', linestyle='--', alpha=0.3)

    plt.tight_layout()

    os.makedirs(os.path.dirname(outpath), exist_ok=True)

    plt.savefig(outpath, bbox_inches="tight")
    plt.close()
