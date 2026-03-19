broj1 = 4

"""if broj1 > 5:
    print("Brojot e pogolem od 5")
    print("Ova e nova poraka vnatre vo if")
else:
    print("Brojot e pomal od 5")
print("Ova e nadvor od if blokot")"""

"""broj1 = int(input("Vnesi broj: "))
broj2 = int(input("Vnesi broj: "))
zbir = broj1 + broj2
if zbir > 100:
    print(f"Zbirot na broevite {broj1} i {broj2} e {zbir} i e pogolem od 100.")
else:
    print("Zbirot e pomal od 100!")

# zadaca 1 : da se napravi programa vo koja korisnikot ke moze da gi vnese stranite na pravoagolnikot da se presmeta plostina i parametar i da se proveki dali plostinata i perimetarot se pogolemi

a = int(input("Vnesi broj za stranata a: "))
b = int(input("Vnesi broj za stranata b: "))

plostina = a * b
perimetar = 2 * a + 2 * b

if plostina > perimetar:
    print("Plostinata e pogolema od perimetarot!")
else:
    print("Perimetarot e pogolem od plostinata!")

# zadaca 2 : da vnese tri broevi koi ke se soberat i da se proveri dali zbirot e paren ili neparen broj

broj1 = int(input("Vnesi broj 1: "))
broj2 = int(input("Vnesi broj 2: "))
broj3 = int(input("Vnesi broj 3: "))

zbir = broj1 + broj2 + broj3 

if zbir % 2 == 0:
    print(f"Zbirot e {zbir} i paren broj!")
else:
    print(f"Zbirot e {zbir} i neparen broj!")"""




"""broj1 = int(input("Vnesi broj: "))
broj2 = int(input("Vnesi broj: "))
zbir = broj1 + broj2

if zbir < 100 and zbir % 2 ==0:
    print(f"Zbirot e pomal od 100 i e paren broj")
# elif --> else if
elif zbir < 500 or zbir % 2 != 0:
    print("Zbirot e pomal od 500 i mozebi ne e paren broj")
elif zbir < 1000:
    rint("Zbirot e pomal od 1000 no pogolem od 500")
else:
    print("Zbirot e pogolem od 1000!")"""


# zadaca 3: da se napravi programa 
# dali brojot e pomal od 50, 
# dali e pomal i ednakov od 50, 
# dali e pogolem od 50 no pomal ili ednakov so 100, 
# dali e pogolem od 100 ili pomal ili ednakov so 135
# dali e pogolem od 135 no pomal ili ednakov na 500
# dali e pogolem od 500

broj = int(input("Vnesi broj: "))

if broj <= 50:
    print("Brojot e pomal ili ednakov na 50!")
elif broj > 50 and broj <= 100:
    print("Brojot e pogolem od 50 no pomal ili ednakov na 100!")
elif broj > 100 and broj <= 135:
    print("Brojot r pogolem od 100 no pomal ili ednakov na 135!")
elif broj > 135 and broj <= 500:
    print("Brojot e pogolem od 135 no pomal ili ednakov na 500!")
elif broj > 500:
    print("Brojot e pogolem od 500!")
