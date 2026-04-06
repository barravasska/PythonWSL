import os

print(f"Lokasi folder saat ini: {os.getcwd()}")
print("Daftar file di folder ini:")

files = os.listdir('.')
for f in files:
    print(f"- {f}")
