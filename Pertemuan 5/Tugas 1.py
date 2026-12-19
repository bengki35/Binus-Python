def void(): 
    print ("""--------------------- 
| Kevin Yobel | 
| Bintaro | 
--------------------- 
""")
void()

def tambah(nilai1 = 1, nilai2 = 1):
    return nilai1 + nilai2

def kurang(nilai1 = 1, nilai2 = 1):
    return nilai1 - nilai2

def bagi(nilai1 = 1, nilai2 = 1):
    return nilai1 / nilai2

def kali(nilai1 = 1, nilai2 = 1):
    return nilai1 * nilai2

def modulus(nilai1 = 1, nilai2 = 1):
    return nilai1 % nilai2

print("""
Menu 
+ = penambahan
- = pengurangan
/ = pembagian
* = perkalian
% = modulus
stop = berhenti
""")

while True:
    Menu = input("Masukan Menu: ")

    if Menu == "+":
        nilai1 = int(input("Masukan Nilai 1: "))
        nilai2 = int(input("Masukan Nilai 2: "))
        plus = tambah(nilai1, nilai2)
        print(f"Hasil Tambah: {plus}")
    elif Menu == "-":
        nilai1 = int(input("Masukan Nilai 1: "))
        nilai2 = int(input("Masukan Nilai 2: "))
        min = kurang(nilai1, nilai2)
        print(f"Hasil Kurang: {min}")
    elif Menu == "/":
        nilai1 = int(input("Masukan Nilai 1: "))
        nilai2 = int(input("Masukan Nilai 2: "))
        sub = bagi(nilai1, nilai2)
        print(f"Hasil bagi: {sub}")
    elif Menu == "*":
        nilai1 = int(input("Masukan Nilai 1: "))
        nilai2 = int(input("Masukan Nilai 2: "))
        times = kali(nilai1, nilai2)
        print(f"Hasil kali: {times}")
    elif Menu == "%":
        nilai1 = int(input("Masukan Nilai 1: "))
        nilai2 = int(input("Masukan Nilai 2: "))
        modu = modulus(nilai1, nilai2)
        print(f"Hasil modulus: {modu}")
    elif Menu == "stop":
        print("Program selesai")
    else:
        print("Unknown")

    ulang = input("Apakah mau coba lagi (Yes / No): ").upper()

    if ulang == "YES":
        continue
    elif ulang == "NO":
        print("Program selesai")
        break
    else:
        print("Unknown")
        break






