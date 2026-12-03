# Soal 2 - Rata-rata Sampai Angka 0

**Konsep:** `while`, kondisi berhenti, variabel penampung (`total` dan `count`), `break`

## Deskripsi

Tulis program yang **meminta bilangan bulat berulang kali** sampai user memasukkan `0`.
Setelah itu, cetak **rata-rata** dari semua bilangan yang dimasukkan. Angka `0` yang menghentikan loop **tidak ikut dihitung**.

Format output: `average = <nilai>`

## Contoh

| Input (satu per baris) | Output |
| --- | --- |
| `1` `2` `3` `0` | `average = 2.0` |
| `1` `2` `0` | `average = 1.5` |
| `-1` `-3` `0` | `average = -2.0` |
| `0` | `no data` |

- `average = 2` juga diterima untuk contoh pertama.
- Jika user langsung memasukkan `0` (belum ada angka yang bisa dirata-rata), cetak `no data`.

## Ketentuan

- Gunakan loop `while`.
- Angka setelah `0` yang pertama tidak perlu dibaca.

## Petunjuk

<details>
<summary>Petunjuk 1 - Analogi kasir</summary>

Bayangkan seorang kasir yang mencatat harga barang satu per satu.
Setiap barang masuk, ia melakukan dua hal: menambah **jumlah uang** dan menambah **jumlah barang**.
Ketika pelanggan berkata "sudah", ia berhenti, lalu membagi jumlah uang dengan jumlah barang.

Di programmu: `total` adalah jumlah uang, `count` adalah jumlah barang, dan angka `0` adalah kata "sudah".

</details>

<details>
<summary>Petunjuk 2 - Jejak program langkah demi langkah (input: 1, 2, 3, 0)</summary>

| Langkah | Input | Proses | `total` | `count` | Output |
| --- | --- | --- | --- | --- | --- |
| Awal | - | siapkan `total` dan `count` | 0 | 0 | - |
| Putaran 1 | `1` | bukan 0, tambahkan ke `total`, `count` naik | 1 | 1 | - |
| Putaran 2 | `2` | bukan 0, tambahkan ke `total`, `count` naik | 3 | 2 | - |
| Putaran 3 | `3` | bukan 0, tambahkan ke `total`, `count` naik | 6 | 3 | - |
| Putaran 4 | `0` | angka 0, loop berhenti (tidak dihitung) | 6 | 3 | - |
| Setelah loop | - | `6 / 3` | 6 | 3 | `average = 2.0` |

Pertanyaan untuk dipikirkan:

- Di mana `input()` harus diletakkan agar tiap putaran meminta angka baru? Kalau salah tempat, loop-mu tidak pernah berhenti (infinite loop).
- Apa yang terjadi kalau `count` masih 0 saat kamu membagi? Itu kasus `no data`.

</details>
