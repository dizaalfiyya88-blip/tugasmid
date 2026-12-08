# NIM  : 22615054
# Nama : Diza Alfiyya Yusnadi
# Soal 3 - Rekap Nilai Praktikum

def rekap(data):
    total = 0
    print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
    print("-" * 40)
    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")
    rata = total / len(data)
    print("-" * 40)
    print(f"Rata-rata nilai akhir kelas: {rata:.2f}")


print("=== Uji A ===")
rekap([("Ain", 80, 90), ("Buna", 75, 85), ("Caca", 90, 88)])

print("\n=== Uji B ===")
rekap([("Diza", 100, 90), ("Ela", 60, 70), ("Fariz", 85, 75)])