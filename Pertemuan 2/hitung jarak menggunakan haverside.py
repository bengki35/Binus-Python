L1 = float(input("Masukan Longitude Tempat Pertama: ")) # -6.1754
l1 = float(input("Masukan Latitude Tempat Pertama: ")) # 106.8272
L2 = float(input("Masukan Longitude Tempat Kedua: ")) # -1.4854
l2 = float(input("Masukan Latitude Tempat Kedua: ")) # 102.4381
 
R = 6.371 #jari jari bumi

import math

R1 = math.radians(L1)
r1 = math.radians(l1)
R2 = math.radians(L2)
r2 = math.radians(l2)

D1 = R2 - R1
D2 = r2 - r1

SinA = math.sin(D1 / 2) **2
CosAxB = math.cos(R1) * math.cos(R2)
SinB = math.sin(D2 / 2) **2

a = SinA + (CosAxB * SinB)

c = 2 * (math.sqrt(a) * math.sqrt(1 - a))

d = R * c

print(f"Jarak Dari Kedua Tempat Adalah: {d}")
