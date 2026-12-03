# Soal 2 - Jumlah Bilangan Prima dalam Sebuah Range
# Baca instruksi lengkap di README.md pada folder ini.

lower = int(input("Masukkan batas bawah: "))
upper = int(input("Masukkan batas atas: "))

# TODO: cek apakah range valid, lalu cetak jumlah semua bilangan prima
#       dari lower sampai upper (lower dan upper ikut dihitung)

total = 0

if (lower > upper) or (lower < 0):
  print("range not valid")
else:
    for number in range(lower, upper+1):
        for pembagi in range(2, number+1):
            if number == pembagi:
                total += number 
                break
            if number % pembagi == 0:
                break
print(total)