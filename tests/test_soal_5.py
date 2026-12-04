"""Test untuk Soal 4: Median of String (karakter diurutkan dulu).

Test menjalankan main.py, memberi input lewat stdin, lalu membandingkan output.
"""

import pathlib
import random
import string
import subprocess
import sys

import pytest

MAIN_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "soal_5_median_of_string"
    / "main.py"
)


def jalankan(teks):
    """Jalankan main.py dengan `teks` sebagai input, kembalikan output (tanpa newline akhir)."""
    try:
        proses = subprocess.run(
            [sys.executable, str(MAIN_PATH)],
            input=teks + "\n",
            capture_output=True,
            text=True,
            timeout=10,
        )
    except subprocess.TimeoutExpired:
        raise AssertionError("program tidak berhenti (ada loop yang tidak pernah selesai?)")
    assert proses.returncode == 0, f"program error:\n{proses.stderr}"
    assert proses.stdout.endswith("\n"), "program tidak mencetak apa-apa (lupa print?)"
    return proses.stdout.rstrip("\r\n")


# ---------------------------------------------------------------
# Contoh dari README
# ---------------------------------------------------------------
@pytest.mark.parametrize(
    "s, expected",
    [
        ("abc", "b"),
        ("cba", "b"),
        ("dcba", "bc"),
        ("python", "op"),
        ("belajar", "e"),
        ("a", "a"),
        ("ba", "ab"),
        ("b a", "a"),
        ("", ""),
    ],
)
def test_contoh_readme(s, expected):
    assert jalankan(s) == expected, f"input {s!r}: output tidak sesuai"


# ---------------------------------------------------------------
# Kasus tambahan
# ---------------------------------------------------------------
@pytest.mark.parametrize(
    "s, expected",
    [
        ("kucing", "ik"),
        ("programming", "m"),
        ("54321", "3"),
        ("4231", "23"),
        ("hello world", "l"),
        ("zyxwv", "x"),
        ("aabb", "ab"),
        ("banana", "ab"),
        ("racecar", "c"),
        # huruf besar diurutkan sebelum huruf kecil (urutan kode karakter)
        ("Python", "no"),
        ("DCBA", "BC"),
        ("dcBA", "Bc"),
    ],
)
def test_kasus_tambahan(s, expected):
    assert jalankan(s) == expected, f"input {s!r}: output tidak sesuai"


# ---------------------------------------------------------------
# Sudah terurut vs terbalik harus menghasilkan median yang sama
# ---------------------------------------------------------------
@pytest.mark.parametrize("n", list(range(1, 27)))
def test_urutan_menaik_dan_menurun(n):
    menaik = string.ascii_lowercase[:n]
    menurun = menaik[::-1]
    if n % 2 == 1:
        expected = menaik[n // 2]
    else:
        expected = menaik[n // 2 - 1] + menaik[n // 2]
    assert jalankan(menaik) == expected, f"salah untuk {menaik!r}"
    assert jalankan(menurun) == expected, f"salah untuk {menurun!r} (sudah diurutkan dulu?)"


# ---------------------------------------------------------------
# String acak (hasil selalu sama setiap kali test dijalankan)
# ---------------------------------------------------------------
@pytest.mark.parametrize("seed", list(range(10)))
def test_string_acak(seed):
    acak = random.Random(seed)
    n = acak.randint(1, 20)
    s = "".join(acak.choice("abcdefghij XYZ123") for _ in range(n))
    terurut = "".join(sorted(s))
    if n % 2 == 1:
        expected = terurut[n // 2]
    else:
        expected = terurut[n // 2 - 1] + terurut[n // 2]
    assert jalankan(s) == expected, f"input {s!r}: output tidak sesuai"
