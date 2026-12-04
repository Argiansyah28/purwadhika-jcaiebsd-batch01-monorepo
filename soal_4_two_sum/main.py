"""
Soal 4: Python Collection Data Types

Jalankan file ini untuk mencoba-coba:
    python soal_4_collection_data_types/main.py

Jalankan test untuk mengecek jawabanmu:
    python -m pytest tests/test_soal_4_collection_data_types.py -v
"""

nums = [2,7, 19,29,100,1]
target = 9

n = len(nums)

# for ptr1 in range(n):
#     for ptr2 in range(ptr1 + 1, n):
#         if nums[ptr1] + nums[ptr2] == target:
#             print("Output: ", [ptr1, ptr2])
#             break

seen = dict()

# Clue 1 - cari pasangan setiap bilangan dengan cara 
# target - angka = pasangannya, cek apakah pasangannya "ada"

# Clue 2 - Buat memori dari angka-angka yang sebelumnya 
# pernah kita lihat, nanti program akan mencari pasangannya dari sini

nums = [2, 3, 3, 2, 4]
target = 7

n = len(nums)
seen = dict()


for i in range(n):
  # print(i)
  if (target - nums[i]) in seen:
    answer = [seen[target-nums[i]], i]
    print(answer)
    break
  if nums[i] not in seen:
    seen[nums[i]] = i


# print(seen)

# hashmap = {}
# for i in range(len(nums)):
#   if target - nums[i] in hashmap:
#     output = [i, hashmap[target - nums[i]]]
# hashmap[nums[i]] = i