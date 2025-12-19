## Gehaltsrechner

arbeitstunden = int(input("Gib deine Wochenarbeitsstunden ein: "))
stundenlohn = float(input("Gib deine Stundenlohn in € ein: "))

wochen_lohn = stundenlohn * arbeitstunden

print(
    f"Du hast diese Woche {arbeitstunden} Stunden gearbeitet, damit hast du {wochen_lohn:.2f} € verdient."
)
