def celcius_ke_fahrenheit(c):
    return (c * 9/5) + 32

c = float(input("Masukkan suhu dalam Celcius: "))
f = celcius_ke_fahrenheit(c)

print(f"{c}°C sama dengan {f}°F")
