import math

r = float(input("Gib den Radius des Kreis ein: "))

area = math.pow(r, 2) * math.pi

umfang = 2 * r * math.pi

print(f"Die Flache betragt {area:.2f} m² und der Umfang ist {umfang:.2f}")
