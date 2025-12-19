x = int(input("Gibe eine Zahl ein: "))

if x >= 0:
    print("Die Zahl ist postiv")
elif x < 0:
    print("Die Zahl ist negativ")
else:
    raise Exception("Keine richtige Zahl einegeben")
