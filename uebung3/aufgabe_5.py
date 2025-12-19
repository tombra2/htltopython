## Widerstande

r_1 = int(input("Gib den ersten Widerstand ein: "))
r_2 = int(input("Gib den zweiten Widerstand ein: "))

r_gesamt = r_1 + r_2
r_para = 1/((1/r_1)+(1/r_2))

print(f"R_ges(Serienschaltung): {r_gesamt}")
print(f"R_ges(Parallelschaltung): {r_para}")

