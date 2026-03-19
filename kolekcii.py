prva_lista = [1,2,3,"a","b","c","zbor", "python", "a","a"]
"""print(prva_lista)

# ako sakame da zememe samo eden podatok od listata, vo site programski jazici broenjeto zapocnuva od nula znaci brojot e e index o

print(prva_lista[6])

#drug nacin na pristap so pozitivno  (od 0 kon 2... od levo kon desno) i negativno indeksiranje obratno (od desno kon levo i indeksot ima vrednost -1,-2..)

print(prva_lista[-4])"""

# ako treba da zememe poveke podatoci odednas so isecoci, go broi 3 no mora do 6 za da dade abc

"""print(prva_lista[3:6])"""

# 

"""for element in prva_lista:
    print(f"Elementi: {element}")"""


# zadaca 1 : Da se kreira niza so proizvolni elementi od 10 elementi i: 
# Da se ispecati elements so index 4, 7 I 8 
# Da se ispecata elementite od index 2 do 6
# Da se ispecati predposledniot element



"""lista = [1,2,3,4,5,6,7,8,9,10,11]
print(lista[4])
print(lista[7])
print(lista[8])
print(lista[2:7])
print(lista[-2])"""

# zadaca 2: Da se kreira niza od 5 elementi, se broevi. Da se iskoristi for ciklus da se pomine niz site broevi i sekoj od broevite da se pomnozi so 2


"""niza = [1, 2, 3, 4, 5]

for element in niza:
    print(f"Elementi: {element*2}")"""


# kako da dodavame elementi vo lista 
# nacin 1 --> go dodavame i avtomatski odi na krajot

prva_lista = [1,2,3,"a","b","c","zbor", "python", "a","a"]
#prva_lista.append("nov element")
"""print(prva_lista)"""

# vtor nacin --> insert na odredeno mesto go vmetnuva elementot

#prva_lista.insert(2,"nov element")
"""print(prva_lista)

# kako da izbriseme elementi od lista
# nacin 1 --> remove brise spored vrednost na elemnt

prva_lista.remove("a")
#print(prva_lista)

# nacin 2 --> pop brise spored index , pop() ako gi ostavime zagradite prazni go brise posledniot index ili pisuvame index pop(3) i ja brise "a"

#prva_lista.pop(3)
#print(prva_lista)

# nacin 3 --> delete list ja brise celata lista ako ostavime bez ()

#del prva_lista

# nacin 4 --> clear gi brise site elemnti no listata si postoi

#prva_lista.clear()

# kolku pati go ima nekoj elemnt

br_povtoruvanja = prva_lista.count("a")
#prva_lista.count("a") ako piseme vaka nema da dade rezultat

print(prva_lista)
print(br_povtoruvanja)

# da gi sortira od najmal do najgolem
lista = [5,3,8,1,9,2]
lista.sort()
print(lista)

lista.sort(reverse=True) # po opagacki redosled najgolemo-najmalo 
lista.sort(reverse=False) # po rastecki isto kako ova lista.sort()
print(lista)"""

# menuvanje na redosledot na elementi od posledni kon napred
"""
prva_lista.reverse()
print(prva_lista) """



# vnesuvanje dinamicki podatoci vo lista so pomos na for ciklus ili while
# FOR -> koga znaeme tocno kolku podatoci ima 
lista = []
"""for i in range (5):
    broj = int(input("Vnesi broj: "))
    lista.append(broj)

print(lista)"""



# WHILE -> koga neznaeme konecen broj
"""
while True:
    broj = int(input("Vnesi broj: "))
    sleden_broj = input("Dali sakate da vnesete sleden broj? (da/ne): ")
    lista.append(broj)
    if sleden_broj.lower() != "da":
        break"""



# Zadaca 3 : 3. Da se napravi programa vo koja ke imate prazna lista na pocetok, so pomos na for ciklus da moze da vnese korisniokt 6 broevi, sekoj od broevi pred vnesuvanje da se pomnozi so 3 i potoa da bide vnesen vo listata. Na kraj ispecate ja krajnata lista
"""
lista = []
for i in range (6):
    broj = int(input("Vnesi broj: "))
    nov_broj = broj * 3
    lista.append(nov_broj)

print(lista)"""


# Zadaca 4: 4. Da se napravi programa vo koja ke imate 2 prazni listi edna za parni edna za ne parni broevi. Korisnikot da moze da vnese proizvolen broj na broevi se doteku ne izbere deka ne saka da vnesuva poveke. Otkako ke vnese broj da se proveri dali broto e paren ili ne paren I da bide dodder vo soodvetnata lista
"""
lista_neparni = []
lista_parni = []
while True:
    broj = int(input("Vnesi broj "))
    if broj % 2 == 0:
        lista_parni.append(broj)
    else:
        lista_neparni.append(broj)
        odgovor = input("Dali sakas da vneses nov broj? (da/ne) ")
    if odgovor.lower() != "da":
        break
print(f"Lista so parni broevi: {lista_parni}")
print(f"Lista so neparni broevi: {lista_neparni}")"""


# Tuple ne mozeme da gi menuvame podatocite, no moze da izvadime ako ni treba nekoj podatok

"""x = (1,2,3,"a","b","c")
print(x[3])
print(x[-1])
print(x[2:5])
x.index("b") # da se vidi redniot broj na podatokot"""

#### SET ##### ne se indeksirani odnosno elementite nemaat reden broj i nemoze da ima duplikati

"""y = {1,2,3,3,3,3,3,"Zdravo","Jabolko","List", "Krusa"}
print(y)
y.add(3)
print(y)
y.remove("List")
print(y)"""

lista_d = [1,1,2,3,4,4,4,4,5,5] # procistuvanje na lista od duplikati
unikaten_set = set(lista_d)
unikatna_lista = list(unikaten_set)
print(unikatna_lista)

# Prasanja: povrzano so Dictionary za sleden cas

"""# 1. Sto e toa API? 
API (Application Programming Interface) е начин преку кој две програми си „зборуваат“ меѓу себе.
# 2. Zosto se koristi i kako se koristi?
за размена на податоци меѓу апликации
# 3. Na koj nacin se razmenuvaat podatocite i zosto taka?
апликацијата испраќа барање (request)
API го прима барањето
серверот го обработува
API враќа одговор (response)
Најчесто преку:
HTTP барања (GET, POST, PUT, DELETE)"""





    
        


    
    
    
    
    
    
    
    
    
    
    
    
    
    
