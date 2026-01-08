import random

def velszamok():
    velszamok = []
    i = 0
    while i < 5:
        velszam = random.randint(1,10)
        velszamok.append(velszam)
        i += 1
    return velszamok

def kiir(velszamok):
    print("II/A, B, C:\n")
    i = 0
    while i < len(velszamok):
        if i < len(velszamok) - 1:
            print(velszamok[i], end="!")
        else:
            print(velszamok[i])
        i += 1

def nagyobb(velszamok):
    darab = 0
    aktualis = 0
    i = 0
    while i < len(velszamok):
        if velszamok[i] > aktualis:
            darab += 1
        aktualis = velszamok[i]
        i += 1
    return darab

def konzol_ir(nagyobb):
    print("II/D, E:")
    print(f"\tNagyobb számok száma: {nagyobb}.")

def fajlba_ir(darab):
    with open("vegeredmeny.txt ", "w", encoding="UTF-8") as f:
        f.write(f"II/F:\n\tNagyobb számok száma: {darab}")