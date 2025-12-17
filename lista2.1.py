lista = ["telefon", "asztal", "Tenger", "kutya", "Tulipán", "fa", "tükör"]

print("T vagy t betűvel kezdődő szavak:")

for szo in lista:
    if szo.lower().startswith("t"):
        print(szo)
