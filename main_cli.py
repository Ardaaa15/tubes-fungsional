import os
import pandas as pd

from input_module import make_row_from_input
from analysis_module import compute_scores, average_score
from recommender import recommend
from visualization import generate_stack_visual
from preprocessing_module import check_required_columns, clean_dataframe, add_wake_hour
from data_store import save_history, load_history

OUTPUT = "outputs"
os.makedirs(OUTPUT, exist_ok=True)

# Target normal
TARGETS = {
    "Sleep_Hours": 8.0,
    "Steps": 7000,
     "Calories_Burned": 500,
    "Water_Intake_ml": 2000,
    "Study_Hours": 3.0,
    "Mood_Score": 7.0
}

def analyze_manual():
    print("\n=== Input Manual ===")

    df = make_row_from_input(
        input("User ID: "),
        input("Tanggal (YYYY-MM-DD): "),
        input("Wake up time (HH:MM): "),
        input("Jam tidur (jam): "),
        input("Langkah: "),
        input("Kalori terbakar: "),
        input("Asupan air (ml): "),
        input("Jam belajar (jam): "),
        input("Mood (1-10): ")
    )

    user = df.iloc[0]["User_ID"]
    filename = f"{OUTPUT}/score_rec_{user}.csv"

    # Run cleaning pipeline (pure functions)
    df_clean = clean_dataframe(df)
    df_clean = add_wake_hour(df_clean)  

    if df_clean.empty:
        print("⚠️ Data invalid setelah pembersihan. Pastikan nilai numerik valid dan Mood 1-10.")
        return

    row = df_clean.iloc[0]

    history = []
    for habit, score in compute_scores(row, TARGETS):
        history.append({
            "User_ID": user,
            "Date": row["Date"],
            "Habit": habit,
            "Score (%)": score,
            "Recommendation": recommend(habit, score)
        })

    df_hist = pd.DataFrame(history)

    # Tambah ke file per-user 
    if os.path.exists(filename):
        old = pd.read_csv(filename)
        df_hist = pd.concat([old, df_hist], ignore_index=True)

    df_hist.to_csv(filename, index=False)
    print(f"\n📁 Riwayat diperbarui: {filename}")

    # Buat ulang visualisasi
    generate_stack_visual(filename, user, f"{OUTPUT}/visualisasi_{user}.png")
    print(f"📊 Visualisasi diperbarui: outputs/visualisasi_{user}.png\n")

def analyze_csv():
    print("\n=== Mode CSV ===")
    path = input("Masukkan path CSV: ")

    if not os.path.exists(path):
        print("❌ File tidak ditemukan.")
        return

    df = pd.read_csv(path)

    # Cek kolom wajib dan beri info ke user
    missing = check_required_columns(df)
    if missing:
        print("❌ File CSV hilang kolom wajib:", missing)
        return

    df_clean = clean_dataframe(df)
    print("\nContoh data terbaca (setelah cleaning):\n")
    print(df_clean.head(), "\n")

def main():
    while True:
        print("\n=== Functional Habit Analyzer ===")
        print("1. Input manual")
        print("2. Analisis CSV")
        print("3. Exit")

        choice = input("\nPilih opsi: ")

        if choice == "1":
            analyze_manual()
        elif choice == "2":
            analyze_csv()
        elif choice == "3":
            print("\n👋 Program selesai.")
            break
        else:
            print("❌ Pilihan tidak valid.")

if __name__ == "__main__":
    main()
