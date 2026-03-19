# Ciklus za povtoruvanje so broenje
# Ciklus za povtoruvanje so uslov

"""for brojac in range (5):
    print("Zdravo")
    print(brojac)"""

"""zbir = 0
for brojac in range(5):
    broj = int(input("Vnesi broj: "))
    zbir = zbir + broj # kratenka zbir += broj
    print(f"Momentalniot zbir e: {zbir}")

print ("Kraj na ciklusot")
print(f"Kraen zbir e: {zbir}")"""

"""for brojac in range(3): nasmesto brojac moze da se napise " i " kako vo zadaca 4
    ime = input("Vnesi ime: ")
    godini = int(input("Vnesi godini: "))
    if godini < 18:
        print(f"{ime} e maloletno lice. So {godini} godini.")"""

# zadaca 4 --> korisnikot ke moze da vnese 5 broevi i da se proveri dali sekoj od broevite e paren ili neparen

""""for i in range(5):
    broj = int(input("Vnesi broj: "))
    if broj % 2 == 0:
        print("Brojot e paren!")
    else: 
        print("Brojot e neparen!")"""



# zadaca 5 --> 5. Da se napravi programa vo koja korisnikot ke moze da vnese strani na 4 kvadrati, 
#                da se presmeta plostina i perimeter i za sekoj da se proveri sto e pogolemo plostinata ili perimetarot
#                Bonus: toa sto ke e pogolemo da se poveri i dali e paren ili ne paren broj


"""for i in range(4):
    a = int(input("Vnesi golemina na strana na kvadrat: "))
    ploshtina = a**2
    perimetar = 4 * a
    
    if ploshtina > perimetar:
        print("Plostinata e pogolema!")
        if (ploshtina % 2 == 0):
            print("Plostinata e paren broj!")
        else:
            print("Ploshtinata e neparen broj")
    else:
        print("Perimetarot e pogolem!")
        if (perimetar % 2 == 0):
            print("Perimetarot e paren broj!")
        else:
            print("Perimetarot e neparen broj ")"""

#br_povtoruvanja = int(input("Kolku pati sakate da se povtori"))
#for i in range (br_povtoruvanja)

#------- so uslov----------

"""broj = 2
while broj % 2 == 0:
    broj = int(input("Vnesi paren broj: "))
    print (f"Vneseniot broj e {broj}")
print("Vnesovte neparen broj !")"""

# nacin dva --> beskonecen ciklus ako ima greska TRUE ili ako sami inicirame BREAK


while True:
    broj = int(input("Vnesi paren broj: "))
    print (f"Vneseniot broj e {broj}")
    if broj % 2 != 0:
        break

print("Vnesovte neparen broj !")







