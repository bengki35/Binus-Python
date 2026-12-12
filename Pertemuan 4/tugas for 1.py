number = int(input("Masukan Nilai: "))

for i in range(number, 0, -1): 
  for j in range(i):
      print(i, end="")
  print() 