# Soal 2 - Climbing Stairs

`Easy` | Konsep: **rekursi**, **memoization**, **membaca dan menulis file**, `try-except`

## Soal

Kamu menaiki sebuah tangga dengan `n` anak tangga. Setiap kali naik, kamu boleh melangkah **1** atau **2** anak tangga.
Ada berapa **cara berbeda** untuk sampai ke anak tangga ke-`n`?

| `n` | Output | Cara-caranya |
| --- | --- | --- |
| `2` | `2` | `1+1`, `2` |
| `3` | `3` | `1+1+1`, `1+2`, `2+1` |
| `5` | `8` | (ada 8 kombinasi) |

Constraints: `1 <= n <= 45`.

Soal ini punya **empat fungsi** di `solution.py`. Kerjakan berurutan dari atas.
Variabel global `CACHE_FILE = "climb_cache.txt"` sudah disediakan.

### Fungsi 1 - `load_cache(path)`

Membaca file cache dan mengembalikan dictionary `{n: jumlah_cara}` dengan **key dan value bertipe `int`**.

- Format file: satu baris per anak tangga, ditulis `n,jumlah_cara`.
- Jika file **tidak ada**, kembalikan `{}`.
- Baris kosong diabaikan.

```
Isi file          Hasil
1,1
2,2          ->   {1: 1, 2: 2, 3: 3}
3,3
```

### Fungsi 2 - `save_cache(cache, path)`

Menulis seluruh isi dictionary `cache` ke file `path`, dengan format yang sama dan **terurut naik berdasarkan `n`**.

- Isi lama file ditimpa.
- Setiap baris diakhiri newline (`\n`).
- Contoh: `save_cache({3: 3, 1: 1, 2: 2}, path)` menghasilkan file:

```
1,1
2,2
3,3
```

### Fungsi 3 - `climb_stairs(n, cache)`

Mengembalikan jumlah cara untuk `n` anak tangga.

- Fungsi ini harus **rekursif**: `climb_stairs` memanggil dirinya sendiri.
- Fungsi ini harus memakai `cache` (dictionary) sebagai **memoization**: cek `cache` lebih dulu, dan jangan hitung ulang jawaban yang sudah ada.
- Setiap hasil yang dihitung harus disimpan ke `cache`. Setelah pemanggilan selesai, `cache` berisi hasil untuk anak tangga `1` sampai `n`.
- Nilai dasar: `1` anak tangga ada 1 cara, `2` anak tangga ada 2 cara.

### Fungsi 4 - `count_ways(n, cache_path=CACHE_FILE)`

Menggabungkan semuanya:

1. Baca cache dari file dengan `load_cache`.
2. Hitung hasilnya dengan `climb_stairs`.
3. Simpan cache kembali ke file dengan `save_cache`.
4. Kembalikan hasilnya.

Dengan begitu, jawaban yang sudah dihitung hari ini tidak perlu dihitung ulang besok, meskipun program sudah ditutup.

## Ketentuan

- Jangan `import` library apa pun.
- `climb_stairs` tidak boleh memakai loop `for` atau `while` untuk menghitung jawabannya. Gunakan rekursi.

## Cara Mengecek

```bash
pytest tests/test_soal_2.py
```

Kamu juga bisa mencobanya langsung. Jalankan dua kali, lalu buka file `climb_cache.txt` yang terbentuk:

```bash
cd soal_2_climbing_stairs
python -c "import solution; print(solution.count_ways(10))"
python -c "import solution; print(solution.count_ways(12))"
```

## Petunjuk

<details>
<summary>Petunjuk 1 - Rekursi dan memoization dengan analogi</summary>

**Rekursi** berarti menyelesaikan masalah besar dengan menyerahkan masalah yang lebih kecil ke "diri sendiri".
Untuk sampai ke anak tangga ke-`n`, langkah terakhirmu pasti dari anak tangga `n-1` (naik 1) atau dari `n-2` (naik 2).
Jadi: `cara(n) = cara(n-1) + cara(n-2)`.

**Memoization** itu seperti buku catatan jawaban. Sebelum bertanya ke asisten "ada berapa cara untuk anak tangga ke-4?", kamu buka buku catatan dulu.
Jika jawabannya sudah tertulis, pakai saja. Jika belum, tanyakan, lalu **tulis** jawabannya di buku.

**File** membuat buku catatan itu tidak hilang saat program ditutup. Besok kamu bisa membukanya lagi.

</details>

<details>
<summary>Petunjuk 2 - Jejak program climb_stairs(5, {})</summary>

| Langkah | Input | Proses | Isi `cache` sesudahnya | Output |
| --- | --- | --- | --- | --- |
| 1 | `n=5` | belum di cache, butuh `n=4` dan `n=3` | `{}` | (menunggu) |
| 2 | `n=4` | belum di cache, butuh `n=3` dan `n=2` | `{}` | (menunggu) |
| 3 | `n=3` | belum di cache, butuh `n=2` dan `n=1` | `{}` | (menunggu) |
| 4 | `n=2` | nilai dasar, simpan | `{2: 2}` | `2` |
| 5 | `n=1` | nilai dasar, simpan | `{2: 2, 1: 1}` | `1` |
| 6 | `n=3` | `2 + 1`, simpan | `{2: 2, 1: 1, 3: 3}` | `3` |
| 7 | `n=2` | **sudah di cache**, langsung pakai | tidak berubah | `2` |
| 8 | `n=4` | `3 + 2`, simpan | `{..., 4: 5}` | `5` |
| 9 | `n=3` | **sudah di cache**, langsung pakai | tidak berubah | `3` |
| 10 | `n=5` | `5 + 3`, simpan | `{..., 5: 8}` | `8` |

Perhatikan langkah 7 dan 9: tanpa memoization, kedua langkah itu akan dihitung ulang dari nol.
Untuk `n = 45`, tanpa memoization program butuh miliaran perhitungan.

</details>

<details>
<summary>Petunjuk 3 - Membaca dan menulis file</summary>

Contoh membaca file, satu baris sekali:

| Input (isi file) | Proses | Output |
| --- | --- | --- |
| baris `"3,3\n"` | `.strip()` membuang `\n`, `.split(",")` memecah menjadi `["3", "3"]`, lalu `int()` mengubah teks menjadi angka | `3` dan `3`, siap dimasukkan ke dictionary |

```python
with open("data.txt", "r") as file:      # membaca
    for line in file:
        ...

with open("data.txt", "w") as file:      # menulis (menimpa isi lama)
    file.write("1,1\n")
```

Untuk file yang tidak ada, `open(..., "r")` melempar `FileNotFoundError`. Kamu bisa menangkapnya dengan `try-except`.

</details>
