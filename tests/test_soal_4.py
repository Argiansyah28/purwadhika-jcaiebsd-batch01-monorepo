"""Test untuk Soal 4: Python Collection Data Types."""

import ast
import importlib.util
import pathlib

import pytest

MAIN_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "soal_4_two_sum"
    / "main.py"
)

_spec = importlib.util.spec_from_file_location("soal_4_main", MAIN_PATH)
soal4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(soal4)


# ---------------------------------------------------------------
# Tugas A: Two Sum
# ---------------------------------------------------------------
@pytest.mark.parametrize(
    "nums, target",
    [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
        ([-1, -2, -3, -4, -5], -8),
        ([0, 4, 3, 0], 0),
    ],
)
def test_two_sum(nums, target):
    hasil = soal4.two_sum(nums, target)
    assert hasil is not None, "two_sum belum mengembalikan apa-apa (masih pass?)"
    assert len(hasil) == 2, "jawaban harus berisi tepat dua indeks"
    i, j = hasil
    assert i != j, "satu elemen tidak boleh dipakai dua kali"
    assert nums[i] + nums[j] == target

