# Soal 4: Python Collection Data Types

**Konsep utama:** `list`, `set`, `dict`, `tuple` dikombinasikan dengan `for`, `while`, dan `if`.

Soal ini berisi **4 tugas kecil** bergaya LeetCode. Kerjakan semuanya di file `main.py`
pada folder ini: hapus `pass` pada setiap fungsi, lalu tulis kodemu.

> Jangan mengubah nama fungsi dan nama parameternya, karena test akan memanggil fungsi tersebut.

---

## Tugas A: Two Sum (`list`)

Diberikan list bilangan bulat `nums` dan sebuah bilangan `target`.
Kembalikan **indeks** dari dua angka yang jika dijumlahkan hasilnya sama dengan `target`.

**Aturan**
- Dijamin selalu ada tepat satu pasangan jawaban.
- Satu elemen tidak boleh dipakai dua kali.
- Urutan indeks pada jawaban bebas, `[0, 1]` dan `[1, 0]` sama-sama benar.

**Contoh**

| `nums` | `target` | Output | Penjelasan |
|---|---|---|---|
| `[2, 7, 11, 15]` | `9` | `[0, 1]` | `2 + 7 = 9` |
| `[3, 2, 4]` | `6` | `[1, 2]` | `2 + 4 = 6` |
| `[3, 3]` | `6` | `[0, 1]` | `3 + 3 = 6` |

**Hint:** Pikirkan cara memeriksa setiap pasangan angka. Hati-hati agar tidak memakai indeks yang sama dua kali.

**Tantangan (opsional):** Bisakah kamu menyelesaikannya dengan **satu loop saja** dengan bantuan `dict`?

---

## Tugas B: Contains Duplicate (`set`)

Diberikan list `nums`. Kembalikan `True` jika ada angka yang muncul **lebih dari satu kali**,
dan `False` jika semua angka unik.

**Contoh**

| `nums` | Output |
|---|---|
| `[1, 2, 3, 1]` | `True` |
| `[1, 2, 3, 4]` | `False` |
| `[5, 5, 5, 5]` | `True` |
| `[]` | `False` |

**Hint:** Sebuah `set` tidak pernah menyimpan dua nilai yang sama. Manfaatkan `set` untuk mengingat angka yang sudah kamu lihat sambil melakukan loop.

---

## Tugas C: First Unique Character (`dict`)

Diberikan string `s`. Kembalikan **indeks** karakter pertama yang hanya muncul **satu kali**.
Jika tidak ada karakter seperti itu, kembalikan `-1`.

**Contoh**

| `s` | Output | Penjelasan |
|---|---|---|
| `"leetcode"` | `0` | `'l'` hanya muncul sekali |
| `"loveleetcode"` | `2` | `'l'` dan `'o'` muncul lebih dari sekali, `'v'` hanya sekali |
| `"aabb"` | `-1` | semua karakter muncul lebih dari sekali |

**Hint:** Hitung dulu berapa kali setiap karakter muncul (karakter sebagai *key*, jumlah sebagai *value*), baru cari karakter pertama yang jumlahnya tepat satu.

---

## Tugas D: Min, Max, dan Total (`tuple`)

Diberikan list angka `nums` (tidak kosong). Kembalikan sebuah **tuple** berisi
`(nilai_terkecil, nilai_terbesar, total)`.

**Aturan:** Dilarang memakai fungsi `min()`, `max()`, dan `sum()`. Hitung sendiri dengan loop.

**Contoh**

| `nums` | Output |
|---|---|
| `[3, 1, 4, 1, 5]` | `(1, 5, 14)` |
| `[10]` | `(10, 10, 10)` |
| `[-2, -8, -1]` | `(-8, -1, -11)` |

**Hint:** Angka pertama di list adalah kandidat awal untuk nilai terkecil sekaligus terbesar. Lalu bandingkan dengan sisa angka lainnya.

---

## Cara Menjalankan

Coba kodemu secara manual:

```bash
python soal_4_collection_data_types/main.py
```

Jalankan test untuk mengecek jawabanmu:

```bash
python -m pytest tests/test_soal_4_collection_data_types.py -v
```

Semua test berstatus `PASSED` berarti soal 4 selesai.

## Commit

```bash
git add soal_4_collection_data_types/main.py
git commit -m "Selesaikan soal 4: collection data types"
git push origin main
```
