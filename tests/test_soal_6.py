"""Test untuk Soal 5: Total Belanja di Warung (Dictionary).

Test menjalankan main.py, memberi input lewat stdin, lalu membandingkan output.
"""

import pathlib
import subprocess
import sys

import pytest

MAIN_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "soal_6_total_belanja"
    / "main.py"
)

# Harga yang sama seperti di main.py (siswa tidak boleh mengubahnya)
# nasi 5000, telur 3000, teh 2000, ayam 12000


def jalankan(barang):
    """Jalankan main.py dengan `barang` (list baris input), kembalikan output (tanpa spasi/newline pinggir)."""
    try:
        proses = subprocess.run(
            [sys.executable, str(MAIN_PATH)],
            input="\n".join(barang) + "\n",
            capture_output=True,
            text=True,
            timeout=10,
        )
    except subprocess.TimeoutExpired:
        raise AssertionError("program tidak berhenti (ada loop yang tidak pernah selesai?)")
    assert proses.returncode == 0, f"program error:\n{proses.stderr}"
    return proses.stdout.strip()


def cek(barang, expected):
    hasil = jalankan(barang)
    assert hasil != "", "program tidak mencetak apa-apa (lupa print total?)"
    assert hasil == str(expected), (
        f"input {barang}: diharapkan output '{expected}' (angka saja), "
        f"tetapi program mencetak '{hasil}'"
    )


# ---------------------------------------------------------------
# Contoh dari README
# ---------------------------------------------------------------
@pytest.mark.parametrize(
    "barang, expected",
    [
        (["nasi", "telur", "teh", "telur", "selesai"], 13000),
        (["nasi", "ayam", "selesai"], 17000),
        (["nasi", "sate", "selesai"], 5000),
        (["teh", "teh", "teh", "selesai"], 6000),
        (["selesai"], 0),
    ],
)
def test_contoh_readme(barang, expected):
    cek(barang, expected)


# ---------------------------------------------------------------
# Kasus tambahan
# ---------------------------------------------------------------
@pytest.mark.parametrize(
    "barang, expected",
    [
        # semua barang tidak dikenal
        (["sate", "bakso", "es jeruk", "selesai"], 0),
        # satu barang saja
        (["ayam", "selesai"], 12000),
        # barang yang sama dibeli banyak
        (["nasi"] * 10 + ["selesai"], 50000),
        # semua jenis barang
        (["nasi", "telur", "teh", "ayam", "selesai"], 22000),
        # campuran barang dikenal dan tidak dikenal
        (["sate", "nasi", "bakso", "teh", "sate", "selesai"], 7000),
        # nama barang case-sensitive: "Nasi" bukan "nasi"
        (["Nasi", "nasi", "selesai"], 5000),
        # urutan tidak berpengaruh
        (["ayam", "teh", "nasi", "telur", "selesai"], 22000),
    ],
)
def test_kasus_tambahan(barang, expected):
    cek(barang, expected)


# ---------------------------------------------------------------
# "selesai" harus benar-benar menghentikan pembacaan
# ---------------------------------------------------------------
def test_baris_setelah_selesai_diabaikan():
    cek(["nasi", "selesai", "ayam", "teh"], 5000)


def test_selesai_di_awal():
    cek(["selesai", "nasi", "nasi"], 0)


def test_input_banyak():
    barang = ["nasi", "telur", "teh", "ayam"] * 250 + ["selesai"]
    cek(barang, 250 * 22000)
