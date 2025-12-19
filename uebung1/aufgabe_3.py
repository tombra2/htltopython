s = input("Gib deine Vorname und 3 beliebige Zahlen ein: ")
zahl_eins = int(input("Gib die erste Zahl ein: "))
zahl_zwei = int(input("Gib die zweite Zahl ein: "))
zahl_drei = int(input("Gib die dritte Zahl ein: "))


ergebnis = (zahl_eins + zahl_zwei + zahl_drei) / 3

print(f"Hallo {s} - Das Mittel der Zahlen ist {ergebnis:.2f} ")
