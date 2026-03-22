import random
#Zad 1
# def szyfrCezara(napis, k):
#     zaszyfrowane = ""
#     for litera in napis.upper():
#         robocza = ord(litera) + k
#         zaszyfrowane += chr(robocza)
#     return zaszyfrowane
#
# def deszyfrCezara(napis, k):
#     zaszyfrowane = ""
#     for litera in napis.upper():
#         robocza = ord(litera) - k
#         zaszyfrowane += chr(robocza)
#     return zaszyfrowane
#
# imie = szyfrCezara("Bartosz", -1)
# deszyfrImienia = deszyfrCezara(imie, -1)
# print(imie, deszyfrImienia)

#permutacje
def losowa_permutacja(x):
    lista = list(range(x))
    random.shuffle(lista)
    return lista

def odwrotnosc_permutacji(lista):
    odwrocona = []
    for _ in lista:
        odwrocona.append(0)
    for i in range(0, len(lista)):
        pozycja = lista[i]
        odwrocona[pozycja] = i
    return odwrocona

program_on = True
while program_on:
    x = input("Podaj liczbę elementów: ")
    if x == "q":
        program_on = False
    else:
        x = int(x)
        losowa =  losowa_permutacja(x)
        print(f"Wylosowana permutacja to {losowa}")
        print(f"Odwrotność tej permutacji: {odwrotnosc_permutacji(losowa)}")