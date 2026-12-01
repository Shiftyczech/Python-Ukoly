# Program vykresluje geometrické tvary složené ze znaků hvězdička.

# A. Funkce pro vykreslení plného čtverce
def ctverec(strana):
    if strana <= 0:
        return None
    radek = 0
    while radek < strana:
        print(strana * "*")
        radek += 1

# B. Funkce pro vykreslení plného obdélníka
def obdelnik(sirka, vyska):
    if sirka <= 0 or vyska <= 0:
        return None
    radek = 0
    while radek < vyska:
        print(sirka * "*")
        radek += 1

# C. Funkce pro vykreslení nevyplněného čtverce
def prazdny_ctverec(strana):
    if strana <= 0:
        return None
    if strana == 1:
        print("*")
        return
    radek = 0
    while radek < strana:
        if radek == 0 or radek == strana - 1:
            print(strana * "*")
        else:
            print("*" + (strana - 2) * " " + "*")
        radek += 1

# D. Funkce pro vykreslení nevyplněného obdélníka
def prazdny_obdelnik(sirka, vyska):
    if sirka <= 0 or vyska <= 0:
        return None
    if vyska == 1:
        print(sirka * "*")
        return
    radek = 0
    while radek < vyska:
        if radek == 0 or radek == vyska - 1:
            print(sirka * "*")
        else:
            print("*" + (sirka - 2) * " " + "*")
        radek += 1

# E. Funkce pro vygenerování levého pravoúhlého trojúhelníka
def trojuhelnik_levy(zakladna):
    if zakladna <= 0:
        return None
    aktualni = 1
    while aktualni <= zakladna:
        print(aktualni * "*")
        aktualni += 1

# F. Funkce pro vygenerování pravého pravoúhlého trojúhelníka
def trojuhelnik_pravy(zakladna):
    if zakladna <= 0:
        return None
    aktualni = 1
    while aktualni <= zakladna:
        mezery = (zakladna - aktualni) * " "
        hvezdicky = aktualni * "*"
        print(mezery + hvezdicky)
        aktualni += 1

# G. Funkce pro vygenerování rovnoramenného trojúhelníka
def trojuhelnik_rovnoramenny(zakladna):
    if zakladna <= 0:
        return None
    # Podle zadání: lichá nebo sudá základna
    if zakladna % 2 != 0:
        aktualni = 1
        while aktualni <= zakladna:
            mezery = (zakladna - aktualni) // 2 * " "
            print(mezery + aktualni * "*" + mezery)
            aktualni += 2
    else:
        aktualni = 2
        while aktualni <= zakladna:
            mezery = (zakladna - aktualni) // 2 * " "
            print(mezery + aktualni * "*" + mezery)
            aktualni += 2

# Hlavní program
print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

pokracovat = True
while pokracovat:
    typ = input("Jaký obrazec chceš vykreslit? (c, o, cn, on, tpl, tpp, tr): ").strip().lower()
    
    if typ == "c":
        strana = int(input("Jak velká má být jeho strana? "))
        ctverec(strana)
    elif typ == "o":
        sirka = int(input("Zadej šířku obdélníka: "))
        vyska = int(input("Zadej výšku obdélníka: "))
        obdelnik(sirka, vyska)
    elif typ == "cn":
        strana = int(input("Jak velká má být jeho strana? "))
        prazdny_ctverec(strana)
    elif typ == "on":
        sirka = int(input("Zadej šířku obdélníka: "))
        vyska = int(input("Zadej výšku obdélníka: "))
        prazdny_obdelnik(sirka, vyska)
    elif typ == "tpl":
        zakladna = int(input("Jak vysoký má být? "))
        trojuhelnik_levy(zakladna)
    elif typ == "tpp":
        zakladna = int(input("Jak vysoký má být? "))
        trojuhelnik_pravy(zakladna)
    elif typ == "tr":
        zakladna = int(input("Jaká má být délka základny? "))
        trojuhelnik_rovnoramenny(zakladna)
    else:
        print("Neplatný typ obrazce.")

    odpoved = input("Chceš vykreslit další obrazec? ").strip().lower()
    if odpoved != "ano":
        pokracovat = False

print("DĚKUJI ZA POUŽITÍ PROGRAMU")