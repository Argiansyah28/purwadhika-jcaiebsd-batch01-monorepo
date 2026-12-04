# Soal 6: Total Belanja di Warung

**Konsep utama:** `dict` (key dan value), `while`, `break`, `if ... in dict`, akumulasi total.

## Deskripsi

Sebuah warung makan menyimpan daftar harga dalam sebuah **dictionary**: *key* adalah nama barang,
*value* adalah harga satuannya. Dictionary ini sudah ada di `main.py`:

```python
harga = {"nasi": 5000, "telur": 3000, "teh": 2000, "ayam": 12000}
```

Seorang pembeli menyebutkan barang yang dibelinya **satu per satu**. Satu barang boleh disebut berkali-kali,
artinya dibeli lebih dari satu. Pembeli mengetik `selesai` jika sudah tidak ada lagi yang dibeli.

Tugasmu: baca nama barang terus-menerus sampai `selesai`, hitung **total harga** seluruh belanjaan,
lalu tampilkan totalnya.

## Aturan

- Setiap baris input berisi satu nama barang.
- Input `selesai` menghentikan pembacaan dan **tidak** dihitung sebagai barang. Baris setelah `selesai` diabaikan.
- Barang yang **tidak ada** di daftar `harga` diabaikan (tidak dihitung dan tidak boleh menyebabkan error).
- Nama barang bersifat *case-sensitive*: `Nasi` tidak sama dengan `nasi`.
- Jika tidak ada barang yang dibeli, totalnya `0`.
- Jangan mengubah isi dictionary `harga`.
- **Jangan** menulis teks di dalam `input()` dan **jangan** mencetak kalimat tambahan.
  Program hanya boleh mencetak **angka total** saja, karena test membandingkan output persis.

## Contoh

Contoh 1, input:

```
nasi
telur
teh
telur
selesai
```

Output:

```
13000
```

Penjelasan: 5000 + 3000 + 2000 + 3000.

| Input (satu barang per baris, diakhiri `selesai`) | Output | Penjelasan |
|---|---|---|
| `nasi`, `ayam`, `selesai` | `17000` | 5000 + 12000 |
| `nasi`, `sate`, `selesai` | `5000` | `sate` tidak ada di daftar harga, jadi diabaikan |
| `teh`, `teh`, `teh`, `selesai` | `6000` | 2000 dibeli 3 kali |
| `selesai` | `0` | tidak ada yang dibeli |

## Hint

- Pola membaca input sampai ada kata penutup sama seperti Soal 1 (sampai angka 0): pakai `while True` dan `break`.
- Untuk memeriksa apakah sebuah barang ada di dictionary, pakai `if barang in harga`.
- Mengambil harga dari dictionary: `harga[barang]`.
- Tambahkan harga ke variabel `total` setiap kali menemukan barang yang valid.

## Tantangan (opsional)

Setelah semua test lulus, coba hitung juga **berapa kali** setiap barang dibeli dan simpan ke dictionary baru,
misalnya `{"nasi": 1, "telur": 2, "teh": 1}`. Kamu boleh mencetaknya untuk bereksperimen, tapi
kembalikan program ke versi yang hanya mencetak total sebelum menjalankan test.

## Cara Menjalankan

Jalankan programmu, lalu ketik nama barang satu per satu:

```bash
python soal_5_total_belanja/main.py
```

Jalankan test untuk mengecek jawabanmu:

```bash
python -m pytest tests/test_soal_5_total_belanja.py -v
```

Semua test berstatus `PASSED` berarti soal ini selesai.

## Commit

```bash
git add soal_5_total_belanja/main.py
git commit -m "Selesaikan soal 5: total belanja"
git push origin main
```
