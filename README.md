# Practice: Conditional and Loop Statements

Repo latihan untuk materi **Programming Fundamental - Conditional and Loop Statements**.
Ada **4 soal** yang harus kamu kerjakan dengan Python. Setiap soal punya folder sendiri berisi
instruksi (`README.md`) dan file `main.py` tempat kamu menulis kode.

## Konsep yang dilatih

| Soal | Judul | Konsep utama |
| --- | --- | --- |
| 1 | [Even, Odd, atau Zero](soal_1_even_odd_zero/README.md) | `if-elif-else`, operator perbandingan |
| 2 | [Rata-rata Sampai Angka 0](soal_2_average_until_zero/README.md) | `while`, kondisi berhenti, `break` |
| 3 | [Bilangan Terbesar dari Tiga Angka](soal_3_largest_of_three/README.md) | `if-elif-else`, logical operator, nested `if` |
| 4 | [Jumlah Bilangan Prima dalam Range](soal_4_sum_of_primes/README.md) | `for` + `range`, nested loop, `break`, `else` pada loop |

## Persiapan

Kebutuhan: Python 3.9 atau lebih baru dan Git.

```bash
# 1. Fork repo ini di GitHub, lalu clone fork milikmu
git clone https://github.com/<username-kamu>/python-conditional-loop-practice.git
cd python-conditional-loop-practice

# 2. (Opsional tapi disarankan) buat virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install pytest untuk cek jawabanmu
pip install -r requirements.txt
```

## Cara mengerjakan

1. Buka folder soal, baca `README.md`-nya.
2. Tulis kodemu di `main.py` pada folder yang sama. Baris yang sudah ada boleh dipakai.
3. Jalankan programmu dan coba input sendiri:

   ```bash
   python soal_1_even_odd_zero/main.py
   ```

4. Cek jawabanmu dengan contoh kasus otomatis:

   ```bash
   pytest tests/test_soal_1.py      # cek satu soal
   pytest                           # cek semua soal
   ```

   Kalau ada kasus yang gagal, pytest akan menampilkan input, output programmu, dan output yang diharapkan.

## Alur Git

Commit setiap kali satu soal selesai, supaya riwayat kerjamu rapi:

```bash
git add soal_1_even_odd_zero/main.py
git commit -m "Selesaikan soal 1: even odd zero"
git push origin main
```

## Aturan umum

- Kerjakan hanya dengan materi yang sudah dipelajari. Jangan `import` library apa pun.
- Jangan ubah isi folder `tests/`.
- Format output harus sama persis dengan contoh di tiap soal (huruf kecil, tanda `=`, dan spasi).
- Prompt di `input("...")` boleh kamu ubah sesukamu.
