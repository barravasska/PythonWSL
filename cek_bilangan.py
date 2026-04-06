angka = [12, 7, 22, 44, 3, 32, 224443032] # Ada NIM kamu di sini
genap = []
ganjil = []

for n in angka:
    if n % 2 == 0:
        genap.append(n)
    else:
        ganjil.append(n)

print(f"Angka Genap: {genap}")
print(f"Angka Ganjil: {ganjil}")
