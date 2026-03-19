# broj1 = 15
# broj2 = 0
# try:
#     broj1 = int(input("Vnesi go prviot broj:"))
#     broj2 = int(input("Vnesi go vtoriot broj:"))
#     delenje = broj1/broj2
#     print(delenje)
# except ZeroDivisionError:
#     print("Ne moze da se deli so nula")
# except ValueError:
#     print("Vnesete validen broj")
# except IndexError:
#     print("Indeksot e nadvor od opseg")


# print("Programata prodolzuva so izvrsuvanje...")


# Zadaca 2: Da se napravi programa vo koja korisnitko vo prazen dictionary ke mode da vnese ime, prezime klas i 5 oceni za nekoj učenek. Da se presmeta prosekot, da se ispecati mailet na ucenikot i da se ispecati ocenata so index 10. Da se testira ubavo programata za da ne more da se sluci gresia


dict = {}
dict["ime"] = input("Vnesete ime na ucenik: ")
dict["prezime"] = input("Vnesete prezime na ucenik: ")
dict["klas"] = input("Vnesete klas na ucenik: ")
dict["oceni"] = []

for i in range(5):
    ocenka = int(input("Vnesete ocena: "))
    dict["oceni"].append(ocenka)
try:
    dict["prosek"] = sum(dict["oceni"]) / len(dict["oceni"])
    print("Prosekor na ucenikot e:", dict["prosek"])
except ZeroDivisionError:
    print("Ne moze da se deli so nula")

try:
    print(dict["email"])
except KeyError:
    print("Vnesete validen key")

try:
    print(dict["oceni"][10])
except IndexError:
    print("Indeksot e nadvor od obseg")













  




