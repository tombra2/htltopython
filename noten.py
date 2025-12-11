## Notenausgabe


punkte = int(input("Gib die Anzahl der Punkte ein die du hattes: "))

if punkte <= 8:
    print("Du hast die Note 5")
elif punkte > 8 and punkte <= 10:
    print("Du hast die Note 4")
elif punkte > 10 and punkte <= 12:
    print("Du hast eine 3 ")
elif punkte > 12 and punkte <= 14:
    print("Du hast ein 2")
elif punkte > 14 and punkte <= 16:
    print("Du hast eine 1")
else:
    print("Eingabe ausserhalb des Bereiches")
