# keep your code DRY (don't repeat yourself)
# local scope: se postoi samo vo funkcijata
# global scope: se sto postoi nadvor od funkcijata

"""def pecati_zdravo(ime,programski_jazik):
    print(f"Zdravo,{ime} ,denes ucime {programski_jazik} !!")"""

"""pecati_zdravo("Ana", "Python")
pecati_zdravo("Jovan", "JavaScript")
pecati_zdravo("Jana", "Java")
pecati_zdravo(programski_jazik="Python", ime="Jana")"""

"""def pecati_zdravo(ime="Bez ime",programski_jazik=""):    # so nezadolzitelen parametar ime=""
    print(f"Zdravo,{ime} ,denes ucime {programski_jazik} !!")

pecati_zdravo(programski_jazik="Python")"""


# Zadaca 2: Da se napravat 4 funkcii za osnovnovnite mat operacii koi ke primaat po 2 parametri, korisnikot da moze da vnese broevi, da se povikaat site funkcii I site funkcii otkako ke ja izvrsat presmetkata da go ispecatat rezultatot

def zbir(a, b):
    return a + b

def razlika(a, b):
    return a - b

def proizvod(a, b):
    return a * b

def kolicnik(a, b):
    if b != 0:
        return a / b
    else:
        return "Deljenje so 0 ne e dozvoleno"

# Vnes na dva broja
broj1 = float(input("Vnesi go prviot broj: "))
broj2 = float(input("Vnesi go vtoriot broj: "))

# Povikuvanje na funkcijite i pecatenje rezultat
print("Zbir:", zbir(broj1, broj2))
print("Razlika:", razlika(broj1, broj2))
print("Proizvod:", proizvod(broj1, broj2))
print("Kolicnik:", kolicnik(broj1, broj2))




# Zadaca 3: Da se napravi funkcija koja ke proveruva dali lice e polnoletno ili maloletno, funkcijata da prima ime i godini. So pomos na for ciklus korisnikot da moze da vnese podatoci za 5 lica i funkcijata da moze da proveri za sekoj dali e polnoleten ili maloleten



def proveri_polnoletenstvo(ime, godini):
    if godini >= 18:
        return f"{ime} e polnoleten."
    else:
        return f"{ime} e maloletno."

# For ciklus za vnes na 5 lica
for i in range(5):
    ime = input(f"Vnesi ime na liceto {i+1}: ")
    godini = int(input(f"Vnesi godini na {ime}: "))
    print(proveri_polnoletenstvo(ime, godini))




"""def zbir_na_broevi(a,b):
    zbir = a + b
    print(f"Zbirot na {a} i {b} e {zbir}")
    return zbir

zbir_rez = zbir_na_broevi(5,10)
print(f"vrateniot rezultat e: {zbir_rez}")"""


# Zadaca 4: Da se napravi funkcii koi ke presmetuvaat plostina i perimetar na pravoagolnik. Korisnikot da vnese strani i da se povikaat funkciite i da se varata rezultatite, potoa da se napravi funkcija koja proveruva dali broj e paren ili ne paren I funkcijata da se povika na 2ta predhodni rezultati

"""# Funkcija za presmetuvanje na plostina
def plostina(a, b):
    return a * b

# Funkcija za presmetuvanje na plostina
def perimetar(a, b):
    return 2 * (a + b)

# Funkcija za paren ili neparen broj
def paren_ili_neparen(broj):
    if broj % 2 == 0:
      return "Paren"
    else:
      return "Neparen"

# Vnes od korisnik
a = int(input("Vnesi ja prvata strana: "))
b = int(input("Vnesi ja vtorata strana: "))

# Funkcii
p = plostina(a, b)
per = perimetar(a, b)

# Rezultati
print("Plostina:", p)
print("Perimetar:", per)

# Proverka parni ili neparni
print("Plostinata e:", paren_ili_neparen(p))
print("Perimetarot e:", paren_ili_neparen(per))"""



def zbir_na_broevi(prv_broj:int, vtor_broj:float):
    """ Funkcija koja presmetuva zbir na dva broja , go pecati i vraka rezultatot"""
    zbir = prv_broj + vtor_broj
    print(f"Zbirot na {prv_broj} i {vtor_broj} e {zbir}")
    return zbir

zbir_rez = zbir_na_broevi()


# 1. gi importirate site potrebni biblioteki
# 2. definirate funkcii
# 3. glavniot del od kodot se pisuva na kraj , toa sto ke se izvrsuva







