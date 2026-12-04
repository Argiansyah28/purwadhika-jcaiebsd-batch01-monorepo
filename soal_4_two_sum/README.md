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

