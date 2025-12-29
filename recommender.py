# pure-function 
def recommend(habit, score):

    # sleep
    if habit == "Sleep_Hours":
        if score < 40:
            return (
                "Kualitas tidurmu masih cukup rendah. "
                "Coba mulai dengan tidur 20–30 menit lebih awal dan hindari layar sebelum tidur. "
                "Rutinitas kecil seperti membaca 1–2 halaman juga bisa membantu tubuh rileks."
            )
        elif score < 70:
            return (
                "Tidurmu sudah lumayan stabil. "
                "Kamu bisa meningkatkan konsistensi dengan jam tidur yang lebih teratur "
                "dan menjaga suasana kamar agar tenang dan nyaman."
            )
        else:
            return (
                "Tidurmu sudah cukup baik dan konsisten. "
                "Pertahankan jadwal ini karena pola tidurmu sudah mendukung produktivitas harian."
            )

    # steps
    if habit == "Steps":
        if score < 40:
            return (
                "Aktivitas fisikmu masih rendah. "
                "Mulai dengan langkah kecil, misalnya berjalan 5–10 menit setelah makan "
                "atau memilih naik tangga jika memungkinkan."
            )
        elif score < 70:
            return (
                "Kamu sudah cukup aktif. "
                "Coba tambah sedikit aktivitas, misalnya jalan sore 10–15 menit "
                "agar tubuh tetap berenergi dan metabolisme lebih optimal."
            )
        else:
            return (
                "Aktivitas fisikmu sangat baik! "
                "Terus pertahankan gaya hidup aktif ini agar tubuh tetap sehat dan bugar."
            )
        
    # calories burned
    if habit == "Calories_Burned":
        if score < 40:
            return (
                "Level aktivitasmu sangat rendah hari ini. "
                "Cobalah melakukan aktivitas ringan seperti jalan cepat 10–15 menit "
                "agar tubuh tetap aktif."
            )
        elif score < 70:
            return (
                "Kalori yang kamu bakar sudah cukup. "
                "Untuk hasil lebih optimal, tambahkan aktivitas sedang "
                "seperti stretching atau berjalan sore."
            )
        else:
            return (
                "Kamu cukup aktif hari ini! "
                "Terus pertahankan aktivitas fisikmu agar tubuh tetap bugar."
            )


    # water
    if habit == "Water_Intake_ml":
        if score < 40:
            return (
                "Asupan air harianmu masih kurang. "
                "Kamu bisa mulai dengan menambahkan 1 gelas air setelah bangun "
                "dan gunakan botol terukur sebagai pengingat."
            )
        elif score < 70:
            return (
                "Asupan airmu cukup baik. "
                "Coba jadwalkan minum tiap 2–3 jam agar tubuh tetap terhidrasi dengan baik."
            )
        else:
            return (
                "Kamu punya kebiasaan minum yang sangat baik. "
                "Pertahankan karena ini membantu fokus, metabolisme, dan kesehatan tubuh."
            )

    # study
    if habit == "Study_Hours":
        if score < 40:
            return (
                "Belajar masih belum konsisten. "
                "Mulai dari yang ringan seperti 10–15 menit per hari dengan metode bertahap "
                "agar lebih mudah membangun kebiasaan."
            )
        elif score < 70:
            return (
                "Kamu sudah lumayan konsisten belajar. "
                "Coba tetapkan target belajar harian atau waktu yang tetap "
                "agar ritme belajarmu semakin stabil."
            )
        else:
            return (
                "Belajarmu sudah teratur dan konsisten. "
                "Pertahankan kebiasaan ini agar hasil belajarmu tetap maksimal."
            )

    # mood
    if habit == "Mood_Score":
        if score < 40:
            return (
                "Perasaanmu cukup naik-turun akhir-akhir ini. "
                "Luangkan waktu sebentar untuk merenung, jurnal syukur, "
                "atau kegiatan yang membuatmu nyaman."
            )
        elif score < 70:
            return (
                "Suasana hatimu cukup stabil. "
                "Kamu bisa meningkatkan kualitas mood dengan tidur cukup, "
                "aktivitas fisik ringan, dan makan makanan bergizi."
            )
        else:
            return (
                "Mood kamu sangat stabil dan positif. "
                "Pertahankan kegiatan dan pola hidup yang membuatmu merasa baik."
            )

    # fallback
    return "Tidak ada rekomendasi."
