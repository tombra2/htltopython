## Quader

a = float(input("Gib die Seite a des Quaders ein: "))
b = float(input("Gib die Seite b des Quaders ein: "))
c = float(input("Gib die Seite c des Quaders ein: "))

volume = 0

if a > 0 and b > 0 and c > 0:
    volume = a * b * c
    print(f"Das Volumen betragt {volume:.3f} cm³")
    if volume < 10:
        print("Kategorie: klein")
    if volume >= 10 and volume <= 1000:
        print("Kategorie: mittel")
    else:
        print("Kategorie: groß")
