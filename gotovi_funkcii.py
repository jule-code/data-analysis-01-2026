def kategorizacija_naracka_spored_suma(red):
    if red["vkupno"] < 30000:
        return "Mala naracka"
    elif red["vkupno"] < 100000:
        return "Sredna naracka"
    else :
        return "Golema naracka"
    
    """
    suma < 30000 - Mala naracka
    suma < = 1000000 - Sredna naracka
    suma > = 100000 - Golema Naracka
    """