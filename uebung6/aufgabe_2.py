print("A Schwarz Tee: 70 €")
print("B Grüner Tee: 80 €")
print("C Krauter Tee: 60 €")
tee = input("Welchen Tee willst du habe: (A,B,C)")

price = 0

match (tee):
    case "A":
        price = 70
        print("Du hast Schwarz Tee gewahlt")
    case "B":
        price = 80
        print("Du hast Grüner Tee gewahlt")
    case "C":
        price = 60
        print("Du hast Krauter Tee gewahlt")

q = input("Willst du auch Zucker um 0.10 Cent exta (j/n): ")
match (q):

    case "j":
        price += 10
        print(f"Ok, hier ist dein Tee mit Zucker. Das macht {price} €")
    case "n":
        print(f"Ok, hier ist dein Tee ohne Zucker. Das macht {price} €")
