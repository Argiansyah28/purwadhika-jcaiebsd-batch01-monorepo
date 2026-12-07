harga = {"nasi": 5000, "telur": 3000, "teh": 2000, "ayam": 12000}

total = 0

while True:
  barang = input()
  if barang == "selesai":
    break
  
  if barang in harga:
    total = total + harga[barang]
    #banyak = barang.count..... blablabla

print(total)