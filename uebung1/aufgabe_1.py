## (a)

x = int(input("Gib deine erste Zahl ein: "))
y = int(input("Gib deine zweie Zahl ein: "))
z = int(input("Gib deine dritte Zahl ein: "))

summe = x + y + z
print(summe)


## (b)

note_1 = int(input("Gib deine erste Note ein: "))
note_2 = int(input("Gib deine zweite Note ein: "))
note_3 = int(input("Gib deine dritte Note ein: "))

summe = note_1 + note_2 + note_3

avg = summe / 3

print(f"Der Notendurschnitt ist {avg:.2f}")


## (c)

x = float(input("Gib den Preis des Produktes ein: "))

brutto = x * 1.2

print(f"Der Bruttopreis ist {brutto:.2f}€")


##(d)

print(
    "Das ist ein Zeitumrechner, hier werden Stunden Minuten und Sekunden in Sekunden umgerechnet."
)
h = int(input("Gib hier die Stunden ein die Umgerechnet werden sollen: "))
m = int(input("Gib hier die Minuten ein die Umgerechnet werden sollen: "))
s = int(input("Gib hier die Sekunden ein die Umgerechnet werden sollen: "))

hour_in_seconds = h * 3600
minuten_in_seconds = m * 60

sekunden_gesamt = hour_in_seconds + minuten_in_seconds + s

print(
    f"Du hast {h} Stunde(n), {m} Minute(n) und {s} Sekunde(n) eingegeben, das enstpricht {sekunden_gesamt}"
)


## (e)

print(
    "Gib die Anzahl der Sekunden ein die du in Stunden, Minuten und Sekunden umrechen willst"
)

x = int(input("Dein Input hier: "))

sekunden_in_stunden = round(x / 3600)
sekunden_in_minuten = round(x % 3600 / 60)
sekunden_in_sekunden = round(x % 3600 % 60)

print(
    f"{x:.2f} Sekunden sind {sekunden_in_stunden} Stunde(n), {sekunden_in_minuten} Minute(n) und {sekunden_in_sekunden} Sekunden"
)
