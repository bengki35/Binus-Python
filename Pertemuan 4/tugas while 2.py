while True:
    a = int(input("Masukan Sisi A: "))
    b = int(input("Masukan Sisi B: "))
    c = int(input("Masukan Sisi C: "))


    if ( a == b == c ):
        print("Jenis Segitiga Sama Sisi")

    elif (a == b) or (a == c) or (b == c):
        print("Jenis Segitiga Sama Kaki")

    elif (a + b < c) or (a + c < b) or (b + c < a):
        print("Jenis Segitiga Bukan Segitiga ")

    elif ( a**2 + b**2 == c**2 ) or ( a**2 + c**2 == b**2 ) or ( b**2 + c**2 == a**2 ):
        print("Jenis Segitiga Siku-siku")

    elif (a != b != c) and ((a + b > c) or (a + c > b) or (b + c > a)):
        print("Jenis Segitiga Sembarang")
      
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