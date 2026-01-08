def regisztracio():
    print("I/A, B:")
    nev = str(input("\tNév: "))
    email = str(input("\n\tEmail cím: "))
    jelszo = str(input("\n\tJelszó: "))

    print("I/C:")
    if len(jelszo) == 6:
        print(f"\tSikeres regisztráció {nev} ({email})")
    elif jelszo == "":
        print("\tSikertelen regisztráció (üres jelszó).")
    else:
        print("\tSikertelen regisztráció (kevés karakter).")