# Soal 1 - Roman to Integer
# Baca instruksi lengkap di README.md pada folder ini.

# Kamus konversi ini didefinisikan di level global (di luar fungsi apa pun).
ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

teks = input("")

def roman_to_int(s):
    jumlah_huruf = len(s)
    result = 0
    for index in range(jumlah_huruf):
        char = s[index]
        value = ROMAN_VALUES[char]

        if index + 1 < jumlah_huruf:
            next_char = s[index + 1]
            next_value = ROMAN_VALUES[next_char]        

        if value < next_value:
            result -= value
        else:
            result += value

    return result
print(roman_to_int(teks))