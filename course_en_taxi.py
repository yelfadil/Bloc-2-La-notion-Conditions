prix = float(input("Prix au compteur : "))

if prix < 0:
    print("Erreur!!: prix invalide")

else:
    heure = int(input("Heure (0 à 23) : "))

    if heure < 0 or heure > 23:
        print("Erreur!!: heure invalide")

    elif heure >= 20 or heure < 6:
        prix = prix * 1.5
        print(f"À payer : {prix:.2f} DH")

    else:
        print(f"À payer : {prix:.2f} DH")