while True:
    nilai = int(input("Masukan angka: "))
    angka = nilai % 2

    if angka == 0:
        print(f"{nilai} adalah angka genap")
    else:
        print(f"{nilai} adalah angka ganjil")
      
    print("""
1. Yes
2. No
""")

    nomer = int(input("Apakah program mau di ulang: "))

    if nomer == 1:
        continue
    elif nomer == 2:
        print("Program selesai")
        break
    else:
        print("Unknown")
        break