# Sistem Prediksi Hujan Berbasis Multi-Parameter Meteorologi
# Kelompok 22
# Deskripsi: Memprediksi apakah akan terjadi hujan berdasarkan syarat-syarat tertentu
# yang ditentukan melalui skor

# KAMUS
# rh = float
# t = float
# dp = float
# p_aw = float
# p_akh = float
# ind_hujan = str
# delta_p = float
# dp_depression = float
# rh_skor = int
# dp_depskor = int
# delta_pskor = int
# ind_hujanskor = int
# total_skor = int
# kategori = str                  
# ulang = str                    
# riwayat = list of str           
# i = int                         
# SUBPROGRAM
# Subprogram Perhitungan Perbedaan Tekanan
def hitung_delta_p(p_aw, p_akh):
    delta_p = p_akh - p_aw
    return delta_p

# Subprogram Perhitungan Dewpoint
def hitung_dewpoint(t, dp):
    dp_depression = t - dp
    return dp_depression

# TAMBAHAN: Subprogram cek kecocokan RH dengan suhu dan titik embun
# Aturan kasar: selisih (t - dp) kira-kira (100 - rh) / 5 (untuk rh >= 50)
def cek_konsistensi(rh, t, dp):
    selisih = t - dp
    if(rh >= 50):
        perkiraan = (100 - rh) / 5
        if(abs(perkiraan - selisih) > 3):
            return False
        else:
            return True
    else:
        # RH rendah tapi suhu dan titik embun hampir sama -> janggal
        if(selisih < 6):
            return False
        else:
            return True

# TAMBAHAN: Subprogram membuat bar skor, contoh skor 5 dari 8 -> #####---
def buat_bar(skor, skor_maks):
    bar = ""
    for i in range(skor_maks):
        if(i < skor):
            bar = bar + "#"
        else:
            bar = bar + "-"
    return bar

# TAMBAHAN: Subprogram saran sesuai kategori
def beri_saran(kategori):
    if(kategori == "besar"):
        return "Bawa payung/jas hujan dan pertimbangkan menunda kegiatan di luar ruangan."
    elif(kategori == "sedang"):
        return "Sebaiknya siapkan payung."
    else:
        return "Cuaca cenderung aman, tetap pantau kondisi."

# ALGORITMA

# TAMBAHAN: program bisa diulang dan hasilnya dicatat di riwayat
ulang = "ya"
riwayat = []

while(ulang == "ya"):

    # Input tiap variabel
    rh = float(input("Masukkan kelembapan relatif dalam persentase (angka 0-100): "))
    while(rh < 0 or rh > 100):
        print("Kelembapan relatif diluar jangkauan (0-100).")
        rh = float(input("Masukkan kelembapan relatif dalam persentase (angka 0-100): "))

    t = float(input("Masukkan suhu udara (C): "))
    dp = float(input("Masukkan suhu titik embun (C): "))
    while (dp > t or dp < 0):
        print("Suhu titik embun tidak bisa lebih dari suhu udara, atau kurang dari 0 C.")
        dp = float(input("Masukkan suhu titik embun (C): "))

    p_aw = float(input("Masukkan tekanan atmosfer awal dalam kurun waktu 3 jam (hPa): "))
    while (p_aw < 0):
        print("Tekanan tidak bisa kurang dari 0 hPa.")
        p_aw = float(input("Masukkan tekanan atmosfer awal dalam kurun waktu 3 jam (hPa): "))

    p_akh = float(input("Masukkan tekanan atmosfer akhir dalam kurun waktu 3 jam (hPa): "))
    while (p_akh < 0):
        print("Tekanan tidak bisa kurang dari 0 hPa.")
        p_akh = float(input("Masukkan tekanan atmosfer akhir dalam kurun waktu 3 jam (hPa): "))

    # TAMBAHAN: .strip().lower() supaya "Ya", "YA", atau "ya " tetap diterima
    ind_hujan = str(input("Apakah dalam 3 jam terakhir sudah hujan (ya/tidak)? ")).strip().lower()
    while (ind_hujan != "ya" and ind_hujan != "tidak"):
        print("Jawaban hanya menerima 'ya' atau 'tidak'.")
        ind_hujan = str(input("Apakah dalam 3 jam terakhir sudah hujan (ya/tidak)? ")).strip().lower()

    if(cek_konsistensi(rh, t, dp) == False):
        print("PERINGATAN: RH tidak cocok dengan suhu dan titik embun, cek lagi input Anda.")

    # Skoring Kelembapan Relatif
    if(rh >= 90):
        rh_skor = 3
    elif(rh >= 77):
        rh_skor = 2
    else:
        rh_skor = 0

    # Skoring Selisih Titik Embun
    dp_depression = hitung_dewpoint(t, dp)
    if(dp_depression <= 3):
        dp_depskor = 2
    else:
        dp_depskor = 0

    # Skoring Perubahan Tekanan
    delta_p = hitung_delta_p(p_aw, p_akh)
    if(delta_p <= -2):
        delta_pskor = 2
    elif(delta_p <= -1):       
        delta_pskor = 1
    else:
        delta_pskor = 0

    # Skoring Indikator Hujan
    if(ind_hujan == "ya"):
        ind_hujanskor = 1
    else:
        ind_hujanskor = 0

    # Perhitungan Total Skor
    total_skor = rh_skor + dp_depskor + delta_pskor + ind_hujanskor

    # Output
    print("\nKRITERIA SKOR")
    print("Kemungkinan besar hujan: Skor 6-8")
    print("Kemungkinan sedang hujan: Skor 3-5")
    print("Kemungkinan kecil hujan: Skor 0-2")

    # TAMBAHAN: Rincian skor per faktor
    print("\nRINCIAN SKOR")
    print(f"Kelembapan relatif   : {rh}% -> skor {rh_skor}")
    print(f"Selisih suhu-embun   : {dp_depression:.1f} C -> skor {dp_depskor}")
    print(f"Perubahan tekanan    : {delta_p:.1f} hPa -> skor {delta_pskor}")
    print(f"Hujan 3 jam terakhir : {ind_hujan} -> skor {ind_hujanskor}")
    print(f"Total skor           : {total_skor}/8 [{buat_bar(total_skor, 8)}]")

    if(total_skor > 5):
        kategori = "besar"
        print(f"\nTerdapat kemungkinan besar akan hujan dengan skor: {total_skor}")
    elif(total_skor >= 3):
        kategori = "sedang"
        print(f"\nTerdapat kemungkinan sedang akan hujan dengan skor: {total_skor}")
    else:
        kategori = "kecil"
        print(f"\nTerdapat kemungkinan kecil akan hujan dengan skor: {total_skor}")

    # TAMBAHAN: Saran dan catat ke riwayat
    print("Saran:", beri_saran(kategori))
    riwayat.append(f"RH {rh}%, suhu {t} C, titik embun {dp} C, tekanan {delta_p:.1f} hPa, hujan {ind_hujan} -> skor {total_skor} ({kategori})")

    # TAMBAHAN: Tanya apakah mau prediksi lagi
    ulang = str(input("\nMau prediksi lagi (ya/tidak)? ")).strip().lower()
    while (ulang != "ya" and ulang != "tidak"):
        print("Jawaban hanya menerima 'ya' atau 'tidak'.")
        ulang = str(input("Mau prediksi lagi (ya/tidak)? ")).strip().lower()
    print()

# TAMBAHAN: Tampilkan riwayat prediksi selama program berjalan
print("RIWAYAT PREDIKSI")
for i in range(len(riwayat)):
    print(f"{i + 1}. {riwayat[i]}")
print("Terima kasih.")
