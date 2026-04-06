import random

angka_rahasia = random.randint(1, 10)
tebakan = 0

print("=== Game Tebak Angka (1-10) ===")

while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakanmu: "))
    if tebakan < angka_rahasia:
        print("Kekecilan, njir! Coba lagi.")
    elif tebakan > angka_rahasia:
        print("Kegedean woi!")

print(f"Mantap Barra! Angkanya emang {angka_rahasia}.")
