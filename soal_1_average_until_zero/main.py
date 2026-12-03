# Soal 2 - Rata-rata Sampai Angka 0
# Baca instruksi lengkap di README.md pada folder ini.

# TODO: minta bilangan bulat berulang kali sampai user memasukkan 0,
#       lalu cetak rata-ratanya (angka 0 tidak ikut dihitung)


jumlah = 0
banyak_data = 0
input_user = -1

while input_user != 0:
    input_user = int(input())
    if input_user == 0 and banyak_data == 0:
        print("no data")
        break
    jumlah += input_user
    banyak_data += 1
else:
    rata_rata = jumlah / (banyak_data - 1)
    print(f"average = {rata_rata}")