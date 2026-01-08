from Adatok import Adatok

megrendelok_lista = []

def fajlbeolvasa():
    f = open("megrendelok.txt", "r", encoding="UTF-8")
    f.readline()
    sorok = f.readlines()
    f.close()

    i = 0
    while i < len(sorok):
        sor = sorok[i].strip().split("$")
        megrendelok = Adatok(sor[0], int(sor[1]), sor[2])
        megrendelok_lista.append(megrendelok)
        i += 1
    return megrendelok_lista

def megrendelesek_szama(lista):
    print("III/A, B:")
    ossz = 0
    while ossz < len(lista):
        ossz += 1
    print(f"\tA megrendelések száma: {ossz}.")

def krumplifej_citromail_hu(lista):
    print("III/C:")
    krumplifej = 0
    i = 0
    while i < len(lista):
        if lista[i].email_cim == "krumplifej@citromail.hu":
            krumplifej += 1
        i += 1
    print(f"\tA „krumplifej@citromail.hu”  címhez tartozó megrendelések száma: {krumplifej}.")

def legutolso_rendeles(lista):
    print("III/D:")
    legutolso = lista[0]
    i = 1
    while i < len(lista):
        if lista[i].rendeles_szama > legutolso.rendeles_szama:
            legutolso = lista[i]
        i += 1
    print(f"\tA legutolsó rendeléshez tartozó email cím: „{legutolso.email_cim}”.")