umur = int(input("Masukan Umur: "))
if (umur == 0 and 1):
  print("Kamu Adalah Baby")
elif (umur == 2 and 3):
  print("Kamu Adalah Toddler")
elif ((umur >= 4) and (umur <= 5)):
  print("Kamu Adalah Preschooler")
elif ((umur >= 6) and (umur <= 12)):
  print("Kamu Adalah Child")
elif ((umur >= 13) and (umur <= 17)):
  print("Kamu Adalah Teenager")
elif ((umur >= 18) and (umur <= 21)):
  print("Kamu Adalah Young Adult")
elif ((umur >= 22) and (umur <= 30)):
  print("Kamu Adalah Pre-adult")
elif ((umur >= 31) and (umur <= 50)):
  print("Kamu Adalah Adult")
elif ((umur >= 51) and (umur <= 70)):
  print("Kamu Adalah Pre-elderly")
else:
  print("Kamu Adalah Elderly")

