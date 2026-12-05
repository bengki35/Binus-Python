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

