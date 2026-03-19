# http://api.open-notify.org/astros.json

import requests
import json
import datetime

"""api_url = "http://api.open-notify.org/astros.json"

rez = requests.get(api_url)
print(rez.status_code)
rez_dic = json.loads(rez.text) #loads go pretvora vo dict za da bide int a ne string
# print(rez_dic)
# print(type(rez_dic))
print(rez_dic["people"][0])"""

# clear - brisenje na terminal
# python ime_na_fajl.py. -startuvanje na programa
# ctrl+z - koga ke se pojavuvaat >>> na pocetok



# _______________ kako da ispratime podatoci na web server__________API

import requests
import json
import datetime



api_url = "https://6e41-77-28-137-47.ngrok-free.app"

#GET
"""rez = requests.get(f"{api_url}/items") # https://6e41-77-28-137-47.ngrok-free.app/items
res_dict = json.loads(rez.text)
print(res_dict)
for todo in res_dict:
    print(f"Name: {todo['name']}, Status: {todo['status']}")"""

#POST
data = {
        "name": "Nov Todo zapis",
        "datetime": str(datetime.datetime.now()),
        "description": "NEkoj opis za todo",
        "status": "TODO"
}
rez = requests.post(f"{api_url}/items", json=data)
print(rez.status_code)
print(rez.text)

# Zadaca 1: Iskoristete go istiot kod i dodadete funkcionalnost koga ke zapocne programata korisniko da bide parson dali saka da gi vidi site todos ili da kreira novo todo. Ako izbere deka saka da gi vidi site, da se prati GET request I da se prikazat site, ako izbere deka saka da kreira nov, da moze preku tastaturata da vnese podatoci i da se isprati POST request

api_url = "https://6e41-77-28-137-47.ngrok-free.app"

izbor = int(input("Vnesete 1 za da gi vidite site zapisi, 2 za da dodadete nov zapis: "))
if izbor == 1:
#GET
    rez = requests.get(f"{api_url}/items") # https://6e41-77-28-137-47.ngrok-free.app/items
    res_dict = json.loads(rez.text)
    for todo in res_dict:
        print(f"Name: {todo['name']}, Status: {todo['status']}")

elif izbor == 2:
    nov_todo = {}
    nov_todo["name"] = input("Vnesete go imeto na todo: ")
    nov_todo["datetime"] = str(datetime.datetime.now())
    nov_todo["description"] = input("Vnesete opis: ")
    nov_todo["status"] = "TODO"

    rez = requests.post(f"{api_url}/items", json=nov_todo)
    print(rez.status_code)
    print(rez.text)

# Zadaca 2: Da se napravat 4 funkcii za osnovnovnite mat operacii koi ke primaat po 2 parametri, korisnikot da moze da vnese broevi, da se povikaat site funkcii I site funkcii otkako ke ja izvrsat presmetkata da go ispecatat rezultatot

# Zadaca 3: Da se napravi funkcija koja ke proveruva dali lice e polnoletno ili maloletno, funkcijata da prima ime i godini. So pomos na for ciklus korisnikot da moze da vnese podatoci za 5 lica i funkcijata da moze da proveri za sekoj dali e polnoleten ili maloleten

# Zadaca 4: Da se napravi funkcii koi ke presmetuvaat plostina i perimetar na pravoagolnik. Korisnikot da vnese strani i da se povikaat funkciite i da se varata rezultatite, potoa da se napravi funkcija koja proveruva dali broj e paren ili ne paren I funkcijata da se povika na 2ta predhodni rezultati

