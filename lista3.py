lista = [3, 6, 9, 12, 15, 18, 20, 21, 24, 27, 30]

print("3-mal osztható páros számok:")

for szam in lista:
    if szam % 2 == 0 and szam % 3 == 0:
        print(szam)
