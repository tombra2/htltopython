x = int(input("Gib ein Zahl ein: "))
y = int(input("Gib eine zweite Zahl ein: "))
z = int(input("Gib eine dritte Zahl ein: "))
counter = 0
if x == z:
    counter += 1
if y == z:
    counter += 1
if x == y:
    counter += 1


print(f"Es sind {counter} Zahlen gleich.")
