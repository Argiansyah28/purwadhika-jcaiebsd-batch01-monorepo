"""
Soal 4: Python Collection Data Types

Kerjakan 4 fungsi di bawah ini. Baca instruksi lengkapnya di README.md
pada folder ini. Hapus `pass` lalu tulis kodemu.

Jalankan file ini untuk mencoba-coba:
    python soal_4_collection_data_types/main.py

Jalankan test untuk mengecek jawabanmu:
    python -m pytest tests/test_soal_4_collection_data_types.py -v
"""


def two_sum(nums, target):
    """Soal 4A (list)

    Kembalikan list berisi dua INDEKS, [i, j], dari dua angka di `nums`
    yang jika dijumlahkan hasilnya sama dengan `target`.
    """
    pass


def contains_duplicate(nums):
    """Soal 4B (set)

    Kembalikan True jika ada angka yang muncul lebih dari satu kali
    di `nums`, dan False jika semua angka unik.
    """
    pass


def first_unique_char(s):
    """Soal 4C (dict)

    Kembalikan INDEKS karakter pertama di string `s` yang hanya muncul
    satu kali. Jika tidak ada, kembalikan -1.
    """
    pass


def min_max_total(nums):
    """Soal 4D (tuple)

    Kembalikan tuple (nilai_terkecil, nilai_terbesar, total) dari `nums`.
    Dilarang memakai min(), max(), dan sum().
    """
    pass


if __name__ == "__main__":
    # Area untuk mencoba kodemu sendiri. Boleh diubah-ubah.
    print("4A:", two_sum([2, 7, 11, 15], 9))          # harapan: [0, 1]
    print("4B:", contains_duplicate([1, 2, 3, 1]))    # harapan: True
    print("4C:", first_unique_char("leetcode"))       # harapan: 0
    print("4D:", min_max_total([3, 1, 4, 1, 5]))      # harapan: (1, 5, 14)
