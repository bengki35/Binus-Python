print("""
Converter Suhu
1. C to F
2. C to K
3. F to C
4. F to K
5. K to C
6. K to F
""")

nomer = (int(input("Masukan Nomer Converter: ")))

suhu = int(input("Masukan Suhu: "))

match nomer:
  case 1:
    C_to_F = (suhu * 1.8) + 32
    print("Hasil Suhu Dari C ke F:", C_to_F, "°F")
  case 2:
    C_to_K = (suhu + 273.15)
    print("Hasil Suhu Dari C ke K:", C_to_K, "K")
  case 3:
    F_to_C = (suhu - 32) / 1.8
    print("Hasil Suhu Dari F ke C:", F_to_C, "°C")
  case 4:
    F_to_K = ((suhu - 32) * 5/9) + 273.15
    print("Hasil Suhu Dari F ke K:", F_to_K, "K")
  case 5:
    K_to_C = (suhu - 273.15)
    print("Hasil Suhu Dari K ke C:", K_to_C, "°C")
  case 6:
    K_to_F = (suhu - 273.15) * 1.8 + 32
    print("Hasil Suhu Dari K ke F:", K_to_F, "°F")
  case _:
    print("Unknown")