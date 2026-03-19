ime = "Jule"
print(ime)
programski_jazik = "Python"
ime = "Ana"
print("Zdravo {} denes ucime {}!".format(ime,programski_jazik))
print (f"Zdravo {ime} denes ucime {programski_jazik}!") # vtor nacin dobivame isto
broj1 = 4
broj2 = 12
print (broj1)
print(broj1 + broj2) # na ovoj nacin nema da go cuva
zbir = broj1 + broj2
print (f"Zbirot na {broj1} i {broj2} e {zbir}.")

#zadaca 1
broj1 = 10
broj2 = 20
zbir = broj1 + broj2
print(zbir)
odzemanje = broj1 - broj2
print(odzemanje)
mnozenje = broj1 * broj2
print(mnozenje)
delenje = broj1 / broj2
print(delenje)

broj3 = 30
print((broj1) * (broj2 + broj3) + broj2 - (broj1 * broj3))

#
# int() = string - integer | int("5") - 54  moze i float za decimalni
broj1 = int(input("Vnesi go prviot broj:"))
broj2 = int(input("Vnesi go vtoriot broj:"))
zbir = broj1 + broj2
print(f"Zbirot na {broj1} i {broj2} e {zbir}.") 


