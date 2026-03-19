#  Zadac 1 : Da se napravi programa vo koja korisnikot ke vnese 2 broevi i da se proveri dali zbirot e pomal od 100
"""

broj1 = int(input("Vnesi broj: "))
broj2 = int(input("Vnesi broj: "))
zbir = broj1 + broj2
if zbir > 100:
    print(f"Zbirot na broevite {broj1} i {broj2} e {zbir} i e pogolem od 100.")
else:
    print("Zbirot e pomal od 100!")




resenie: Vnesi broj: 50
Vnesi broj: 60
Zbirot na broevite 50 i 60 e 110 i e pogolem od 100."""


# Zadaca 2 : Da se napravi programa vo koja korisnikot ke vnese godina na ragjanje, ke se presmeta kolku godini e i da se odredi dali e maloleten ili polnoleten
"""
godina_ragjanje = int(input("Vnesi godina na ragjanje "))
tekovna_godina = 2026

godini = tekovna_godina - godina_ragjanje
print("Imate", {godini}, "godini")

if godini < 18:
    print("Maloleten/na")
else:
    print("Polnoleten/na")



resenie: Vnesi godina na ragjanje 1950
Imate {76} godini
Polnoleten/na"""


# Zadaca 3 : Da se napravi programa vo koja korisnikot ke vnese strani na dva pravoagolnici, da se presmeta plostinata i da se proveri koj pravoagolnik e pogolem
"""
a1 = int(input("Vnesi strana a1: "))
b1 = int(input("Vnesi strana b1: "))

a2 = int(input("Vnesi strana a2: "))
b2 = int(input("Vnesi strana b2: "))

p1 = a1 * b1
p2 = a2 * b2

print("Plostina na prviot:", p1)
print("Plostina na vtoriot:", p2)

if p1 > p2:
    print("Prviot pravoagolnike pogolem")
elif p2 > p1:
    print("Vtoriot pravoagolnik e pogolem")
else:
    print("Pravoagolnicite se sdnakvi")


resenie: Vnesi strana a1: 5
Vnesi strana b1: 4
Vnesi strana a2: 3
Vnesi strana b2: 4
Plostina na prviot: 20
Plostina na vtoriot: 12
Prviot pravoagolnike pogolem"""



# Zadaca 4 : Da se napravi programa vo koja korisnikot ke vnese goleminite na aglite na triagolnici, i da se proveri dali so tie golemini moze da se kreira triagolnik(zbirot treba da bide 180)
"""
agol1 = int(input("Vnesi prv agol: "))
agol2 = int(input("Vnesi vtor agol: "))
agol3 = int(input("Vnesi tret agol: "))

if agol1 + agol2 + agol3 == 180:
    print("Moze da se formira triagolnik")

else:
    print("Nemoze da se formira triagolnik")


resenie 1: Vnesi prv agol: 60
Vnesi vtor agol: 60
Vnesi tret agol: 60
Moze da se formira triagolnik

resenie 2: Vnesi prv agol: 30
Vnesi vtor agol: 60
Vnesi tret agol: 90
Moze da se formira triagolnik"""



# Zadaca 5 : Da se napravi programa vo koja korisnikot ke vnese broj i da se proveri dali toj broj e paren ili ne paren
"""
broj = int(input("Vnesi broj: "))

if broj % 2 == 0:
    print("Brojot e paren")
else:
    print("Brojot e neparen")



resenie 1:Vnesi broj: 7
Brojot e neparen

resenie 2: Vnesi broj: 12
Brojot e paren"""


    
