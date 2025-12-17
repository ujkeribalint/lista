lista = ["telefon", "asztal", "Tenger", "kutya", "Tulipán", "fa", "tükör"]
uj_lista = []

for szo in lista:
    if szo.lower().startswith("t"):
        uj_lista.append(szo)

print("Az új listába került szavak:")
print(uj_lista)
