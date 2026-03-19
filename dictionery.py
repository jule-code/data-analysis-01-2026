# kreiranje



x = {
    "ime":"Jana",
    "prezime":"Micevska",
    "godini":"1",
    "tel_broj":["070123456", "072123456"], # ako sakame da dodademe poveke broevi kreirame lista []
    "email":{
        "sluzben":"mail@kompanija,com",
        "privaten":"mail@example.com" # ili dic. vo dict. {}
    }
}

# kako go koristime for ciklus za dict.

"""for i in x: # so ovaa naredba minuvame niz indexsi
    #print(i) ili 
    #print(x["ime"])

for index in x.keys():
        print(index)"""
   

# for value in x.values():   # minuvame niz vrednosti
#       print(value)
   
# for index, value in x.items(): # minuvame niz indexsi i vrednosti
#       print(f"{index} - {value}")


#x["email"] = "mail@example.com" # so ovaa naredba izvrsuvame dve operacii : dodavanje na index ako ne postoi , ili update ako postoi veke


#x2 = {"adresa":"Ul bez broj", "email":"mail@example.com"} # dodavame poveke indeksi so vrednost "index":"vrednost"
#x.update(x2)

#print(x["email"]["sluzben"])
#print(x["tel_broj"][0])

# Zadaca 1: Da se napravi dictionary koj ke ima indexi ime, prezime i codini. Da se proveri spored iodinate dali licetoe e polnoletno ili ne i da se zacuva vo nov index.

"""x = {
    "ime":"Jana",
    "prezime":"Micevska",
    "godini": 12,
}

if x["godini"] >= 18:
    x["polnoleten"] = True
else:
    x["polnoleten"] = False

#print(x)
x["vozrast"] = "polnoletno"""


# Zadaca 2 : Da se napraví prazen dictionary, korisnikot da moze da vnese 2 broevi koi se strani na pravoagolnik i da se dodadat anatre vo dictionary. Potoa da se presmeta perimeter i plostina i da se zacuvaat vnatre vo dictionary.

"""x = {}
x["strana1"] = int(input("vnesi prva strana" ))
x["strana2"] = int(input("vnesi vtora strana" ))
x["perimetar"] = 2 * (x["strana1"] + x["strana2"])
x["plostina"] = x["strana1"] * x["strana2"]"""
#print(x)


# kako da briseme podatoci od dictionery {} na primer godini

#x.pop("godini")
#del x["godini"] # ako ne stavime index ke ja izbrise cela

#x.clear() # ke izbrise index ake ja zacuva dict.

#print(x)


# Zadaca 3 : Da se napravi prazen dictionary, vo koj sto korisnikot ke mode da vnese ime, prezime, oddelenie na ucenik. Potoa so pomos na for ciklus vo posebna lista da se vnesat 7 oceni, otkako ke bidat vneseni ocenite da se vnesat vo dictionary. Da se presmeta prosek na ucenikot i da se zacuva vo nov index. So pomos na for ciklus da se ispecatat site podatoci koi gi ima za ucenikot

"""ucenik = {}

ucenik["ime"] = input("Внеси име: ")
ucenik["prezime"] = input("Внеси презиме: ")
ucenik["oddelenie"] = input("Внеси одделение: ")



oceni = []
for i in range(7):
    ocena = float(input(f"Внеси оцена број {i+1}: "))
    oceni.append(ocena)



ucenik["oceni"] = oceni



prosek = sum(oceni) / len(oceni)
ucenik["prosek"] = prosek



print("\n--- Податоци за ученикот ---")
for kluc, vrednost in ucenik.items():
    print(f"{kluc}: {vrednost}")"""


# _________________________________API______________________


# Dictionary -> toa sto vo pajton se narekuva , nadvor vo programiranje e json struktura {} i poteknuva od programskiot jazik java script
# csv i json se najcesti fajlovi za razmena na podatoci,pokraj web serverite, univerzalni se i sekoj programski jazik moza da gi razbere
# kako generirame json file od dictionari? potrebna ni e biblioteka (zbir od naredbi) 

import json

x = {
    "ime":"Jana",
    "prezime":"Micevska",
    "godini":"1",
    "tel_broj":["070123456", "072123456"], # ako sakame da dodademe poveke broevi kreirame lista []
    "email":{
        "sluzben":"mail@kompanija,com",
        "privaten":"mail@example.com" # ili dic. vo dict. {}
    }
}
# mu kazuvame na pajton da otvori nekoj file, w(write da zapiseme), r(read da citame) ima i drugi
with open("nov_fajl.json","w") as file:
   json.dump(x,file)                      # dump go zema dictionery i kreira json file , json.dump(x,file, indent=4) go cuva vo eden red za da ne zafaka mesto (64 i 233 bytes) no ako sakame da go vidime popregledno pisuvame indent=4 za da vovlece mesta
                
print("File e kreiran i zacuvan")

# 1xx - Informativni HPPT vraka kod od baranje
# 2xx - Uspesno
# 3xx - Prenasocuvanje
# 4xx - Greska, no na strana na korisnikot
# 5xx - Greska, no na strana na aplikacija

# 200 - Uspesno
# 201 - Uspesno kreiran podatok
# 301 - Prenasocuvanje
# 400 - Greska od korisnikot, nesto nedostasuva ili pogresen format
# 401 - Ne avotriziran pristap
# 403 - Zabranet pristap
# 404 - Podatok ne e pronajden