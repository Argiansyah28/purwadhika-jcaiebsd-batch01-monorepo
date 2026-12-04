# Soal 5: Median of String

**Konsep utama:** `sorted()`, `len()`, indeks, `if / else` (ganjil atau genap), operator `%` dan `//`.

## Deskripsi

Median adalah nilai yang berada **di tengah setelah data diurutkan**. Pada soal ini, datanya adalah
karakter-karakter dari sebuah string.

Program membaca **satu baris** teks `s`, lalu:

1. **Urutkan** semua karakter pada `s` dari kecil ke besar.
2. Ambil karakter yang berada di tengah dari hasil urutan tersebut:
   - **1 karakter** jika jumlah karakter **ganjil**,
   - **2 karakter** jika jumlah karakter **genap** (ditampilkan menyambung tanpa spasi, sesuai urutan),
   - **baris kosong** jika `s` kosong.

## Urutan Karakter

Karakter diurutkan berdasarkan kode karakternya (seperti urutan bawaan Python):

- spasi lebih dulu dari angka,
- angka lebih dulu dari huruf besar,
- huruf besar lebih dulu dari huruf kecil.

Contoh: `"b a"` jika diurutkan menjadi `" ab"` (spasi, `a`, `b`).

## Aturan

- Spasi dan tanda baca dihitung sebagai karakter biasa.
- Karakter yang sama boleh muncul lebih dari sekali, semuanya tetap dihitung.
- Baris `s = input()` sudah disediakan di `main.py`, jangan diubah.
- **Jangan** menulis teks di dalam `input()` dan **jangan** mencetak kalimat tambahan.
  Program hanya boleh mencetak hasilnya saja, karena test membandingkan output persis.

## Contoh

| Input | Setelah diurutkan | Output | Penjelasan |
|---|---|---|---|
| `abc` | `abc` | `b` | 3 karakter (ganjil), tengahnya `b` |
| `cba` | `abc` | `b` | harus diurutkan dulu, hasilnya sama dengan `abc` |
| `dcba` | `abcd` | `bc` | 4 karakter (genap), dua tengahnya `bc` |
| `python` | `hnopty` | `op` | 6 karakter (genap) |
| `belajar` | `aabejlr` | `e` | 7 karakter (ganjil), karakter `a` yang sama dihitung dua kali |
| `a` | `a` | `a` | hanya satu karakter |
| `ba` | `ab` | `ab` | 2 karakter, keduanya di tengah |
| `b a` | ` ab` | `a` | spasi juga karakter dan ikut diurutkan |
| (baris kosong) | (kosong) | (baris kosong) | string kosong |

## Hint

- `sorted(s)` menghasilkan **list** berisi karakter-karakter `s` yang sudah terurut.
  Coba `print(sorted("python"))` untuk melihat bentuknya.
- Jika ingin kembali menjadi string, gunakan `"".join(...)`. Misalnya `"".join(sorted("python"))`.
- Pakai `len(...)` untuk mengetahui jumlah karakter, dan simpan ke sebuah variabel.
- Sebuah bilangan genap jika `n % 2 == 0`.
- Indeks tengah dapat dicari dengan pembagian bulat `//`. Coba tulis di kertas untuk jumlah karakter 5 dan 6
  (indeks berapa saja yang ada di tengah?), lalu cari polanya.
- Jangan lupa kasus string kosong.

## Cara Menjalankan

Jalankan programmu, lalu ketik satu baris teks dan tekan Enter:

```bash
python soal_4_median_of_string/main.py
```

Jalankan test untuk mengecek jawabanmu:

```bash
python -m pytest tests/test_soal_4_median_of_string.py -v
```

Semua test berstatus `PASSED` berarti soal ini selesai.

## Commit

```bash
git add soal_4_median_of_string/main.py
git commit -m "Selesaikan soal 4: median of string"
git push origin main
```
