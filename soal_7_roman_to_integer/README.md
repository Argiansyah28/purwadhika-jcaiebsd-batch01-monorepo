# Soal 1 - Roman to Integer

`Easy` | Konsep: function, `return`, **namespace scope**, dictionary

## Soal

Angka Romawi dibentuk dari tujuh simbol berikut:

| Simbol | Nilai |
| --- | --- |
| `I` | 1 |
| `V` | 5 |
| `X` | 10 |
| `L` | 50 |
| `C` | 100 |
| `D` | 500 |
| `M` | 1000 |

Biasanya simbol ditulis dari yang terbesar ke yang terkecil, lalu nilainya dijumlahkan. Contoh: `XII` adalah `10 + 1 + 1 = 12`.
Ada enam pengecualian, yaitu saat simbol yang lebih kecil ditulis **di depan** simbol yang lebih besar, nilainya **dikurangkan**:

- `IV` = 4 dan `IX` = 9
- `XL` = 40 dan `XC` = 90
- `CD` = 400 dan `CM` = 900

Tulis fungsi `roman_to_int(s)` yang mengubah string angka Romawi `s` menjadi bilangan bulat.

```python
def roman_to_int(s):
    ...
```

### Contoh 1

```
Input    : s = "III"
Output   : 3
Penjelasan: 1 + 1 + 1 = 3
```

### Contoh 2

```
Input    : s = "LVIII"
Output   : 58
Penjelasan: L = 50, V = 5, III = 3, jadi 50 + 5 + 3 = 58
```

### Contoh 3

```
Input    : s = "MCMXCIV"
Output   : 1994
Penjelasan: M = 1000, CM = 900, XC = 90, IV = 4, jadi 1000 + 900 + 90 + 4 = 1994
```

### Constraints

- `s` hanya berisi karakter `I`, `V`, `X`, `L`, `C`, `D`, `M`.
- `s` dijamin angka Romawi yang valid dengan nilai antara 1 dan 3999.

## Ketentuan khusus: namespace scope

Di `solution.py`, kamus konversi `ROMAN_VALUES` sudah didefinisikan di **level global** (di luar fungsi).
Fungsimu harus **memakai kamus global itu**.

- Jangan membuat kamus baru atau menyalin `ROMAN_VALUES` di dalam fungsi.
- Jangan mengubah isi `ROMAN_VALUES` dari dalam fungsi.
- Jangan menambahkan parameter baru pada `roman_to_int`.

Test akan mengganti isi `ROMAN_VALUES` lalu memanggil fungsimu. Hasilnya harus ikut berubah jika fungsimu benar-benar membaca kamus global.

## Cara Mengecek

```bash
pytest tests/test_soal_1.py
```

## Petunjuk

<details>
<summary>Petunjuk 1 - Namespace scope dengan analogi</summary>

Python mencari sebuah nama variabel secara berurutan: **local** (di dalam fungsi), **enclosing** (fungsi pembungkus), **global** (level file), lalu **built-in**.

Analogi: bayangkan sebuah gedung. Papan tulis di dalam sebuah kamar hanya dipakai orang di kamar itu (**local**).
Papan pengumuman di lobi boleh dibaca semua kamar (**global**).

- **Membaca** papan lobi dari dalam kamar tidak perlu izin apa pun. Di Python, membaca variabel global dari dalam fungsi tidak butuh kata kunci `global`.
- Kalau kamu menulis catatan **bernama sama** di papan kamar, papan lobi tidak berubah. Kamu hanya membuat catatan baru yang berlaku di kamar itu. Di Python, memberi nilai ke nama variabel di dalam fungsi membuat variabel **lokal** yang menutupi variabel global bernama sama.

Contoh kecil:

```python
HARGA = {"kopi": 15000}

def lihat_harga(menu):
    return HARGA[menu]      # membaca global, tidak perlu 'global'

def salah():
    HARGA = {"kopi": 1}     # ini variabel LOKAL baru, HARGA global tidak berubah
    return HARGA["kopi"]
```

</details>

<details>
<summary>Petunjuk 2 - Cara berpikir: bandingkan dengan simbol berikutnya</summary>

Aturan pengurangan bisa diringkas: jika nilai sebuah simbol **lebih kecil** dari nilai simbol **setelahnya**, kurangkan. Jika tidak, tambahkan.

Jejak untuk `s = "MCMXCIV"`:

| Langkah | Input (simbol, simbol berikutnya) | Proses | Total |
| --- | --- | --- | --- |
| 1 | `M` (1000), `C` (100) | 1000 tidak lebih kecil dari 100, **tambah** 1000 | 1000 |
| 2 | `C` (100), `M` (1000) | 100 lebih kecil dari 1000, **kurang** 100 | 900 |
| 3 | `M` (1000), `X` (10) | **tambah** 1000 | 1900 |
| 4 | `X` (10), `C` (100) | 10 lebih kecil dari 100, **kurang** 10 | 1890 |
| 5 | `C` (100), `I` (1) | **tambah** 100 | 1990 |
| 6 | `I` (1), `V` (5) | 1 lebih kecil dari 5, **kurang** 1 | 1989 |
| 7 | `V` (5), tidak ada | simbol terakhir, **tambah** 5 | **1994** |

Pertanyaan untuk dipikirkan: bagaimana kamu menangani simbol **terakhir**, yang tidak punya simbol berikutnya?

</details>
