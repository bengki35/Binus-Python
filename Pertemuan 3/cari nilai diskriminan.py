a = int(input("Masukan Nilai A: "))
b = int(input("Masukan Nilai B: "))
c = int(input("Masukan Nilai C: "))

nilai = b**2 - (4 * a * c)

import math

if ( a == 0):
  print("Ini Bukan Persamaan Kuadrat")
elif ( nilai > 0 ):
  print("Ini Memiliki Akar Yang Berbeda")
  print(f"{a}x² + {b}x + {c} = 0")
  print("Nilai Diskriminan Adalah:", nilai)
  x1 = (-b + math.sqrt(nilai)) / (2 * a)
  x2 = (-b - math.sqrt(nilai)) / (2 * a)
  print("Nilai Akar X1 Adalah:", x1)
  print("Nilai Akar X2 Adalah:", x2)
elif ( nilai < 0 ):
  print("Ini Memiliki Akar Imajiner")
  print(f"{a}x² + {b}x + {c} = 0")
  print("Nilai Diskriminan Adalah:", nilai)
  print("Rumus X1 = (-b + √ Diskriminan) / 2 x a")
  print("Rumus X2 = (-b - √ Diskriminan) / 2 x a")
elif ( nilai == 0 ):
  print("Ini Memiliki Akar Ganda")
  print(f"{a}x² + {b}x + {c} = 0")
  print("Nilai Diskriminan Adalah:", nilai)
  x1 = (-b + math.sqrt(nilai)) / (2 * a)
  x2 = (-b - math.sqrt(nilai)) / (2 * a)
  print("Nilai Akar X1 Adalah:", x1)
  print("Nilai Akar X2 Adalah:", x2)

