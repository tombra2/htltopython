x = float(input("Geben Sie den Betrag der Handyrechung ein: "))

m = int(input("Anzahl der Minuten: "))

s = int(input("Anzahl der SMS: "))

g = float(input("Verbrauchtes Datenvolumen: "))

preis_pro_gb = (x-(m*0.03) - (s * 0.01))/g

print(f"Ein GigaByte Datenvolumen kostet {preis_pro_gb:.2f}")
