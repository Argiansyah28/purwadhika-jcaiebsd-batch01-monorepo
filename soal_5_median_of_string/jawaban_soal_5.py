s = input()

huruf = sorted(s)
jumlah = len(huruf)

if jumlah == 0:
  print("")
elif jumlah % 2 == 1:
  tengah = jumlah // 2
  print(huruf[tengah])  
else:
  tengah = jumlah // 2
  print(huruf[tengah - 1] + huruf[tengah])