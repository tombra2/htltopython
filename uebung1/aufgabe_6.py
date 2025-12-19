import math
## Der Satz des Pythagoras (a)

a = int(input("Bitte geben Sie die 1. Kathete ein: "))
b = int(input("Bitte gebeie die 2. Kathete ein: "))

c = math.isqrt(a**2 + b**2)


## (b)
area = a * b / 2
print(f"Hypotnenuse: {c}")
print(f"Die Flache des Dreieck mit der Kathete {a} und {b} ist {area} m²")
