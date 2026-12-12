nilai_nilai = {
    "A": 4.00,
    "A-": 3.75,
    "B+": 3.50,
    "B": 3.00,
    "B-": 2.75,
    "C+": 2.50,
    "C": 2.00,
    "C-": 1.75,
    "D": 1.50,
    "E": 1.20,
}

list_nilai = []

while True:
    kategori = input("Masukkan Kategori Nilai (Tekan Enter untuk Berhenti): ").strip().upper()
  
    if kategori == "":
        break

    if kategori in nilai_nilai:
      list_nilai.append(nilai_nilai[kategori])
    else:
      print("Nilai tidak valid")

if len(list_nilai) > 0:
    rata_rata = sum(list_nilai) / len(list_nilai)
    print(f"Rata-rata nilai: {rata_rata:.2f}")
else:
    print("Tidak ada data yang dimasukkan.")
      




