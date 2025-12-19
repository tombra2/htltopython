x = int(input("Gib eine Zahl ein: "))
y = int(input("Gib eine zweite Zahl ein: "))
z = int(input("Gib eine dritte Zahl ein: "))


if x != y and x != z and z != x:
    print("Alle Zahlen sinder verschieden")
if x == y and x == z or y == x and y == z or y == z and y == x:
    print("Mindestens 2 Zahlen sind gleich")
if x >= 0 and y >= 0 and z >= 0:
    print("Alle Werte sind positv")
if x < 0 and y < 0 and z < 0:
    print("Alle Werte sind negativ")
if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
    print("Alle Zahlen sind gerade")
if x % 2 != 0 and y % 2 != 0 and z % 2 != 0:
    print("Alle Zahlen sind ungerade")
