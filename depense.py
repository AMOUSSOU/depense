
depenses = []          # Liste pour stocker toutes les dépenses
cumul_mensuel = 0      # Total du mois

print("=== SUIVI DES DÉPENSES ===")

continuer = True
while continuer:
    
    date_str = input("Date (JJ/MM/AAAA) ou ENTER pour finir : ")
    
    if date_str == "":    # Si le champ est vide on arrête la saisie
        break

    # le Montant dépensé
    montant = float(input("Montant dépensé : "))

    # le Type de dépense 
    type_dep = input("Type de dépense : ")

    # On ajoute la dépense dans la liste
    depenses.append([date_str, montant, type_dep])

    # On met à jour le cumul mensuel
    cumul_mensuel += montant

    print("→ Dépense enregistrée !\n")

    # on Demande à l'utilisateur s'il veut continuer
    choix = input("Voulez-vous saisir une autre valeur ? (0 = oui, 1 = non) : ")
    if choix == "1":
        continuer = False
    else:
        continuer = True


# Ici on va créer le Menu

def afficher_tableau():
    print("\n=== TABLEAU DES DÉPENSES ===")
    print("N°   Date         Dépense (FCFA)    Type")
    print("-----------------------------------------------")

    for i, d in enumerate(depenses, start=1):
        print(f"{i:<4} {d[0]:<12} {d[1]:<14.2f} {d[2]}")

    print("-----------------------------------------------")
    print(f"TOTAL DU MOIS : {cumul_mensuel:.2f} FCFA\n")


def total_par_date():
    date_recherche = input("Entrez la date (JJ/MM/AAAA) : ")
    total = 0

    for d in depenses:
        if d[0] == date_recherche:
            total += d[1]

    print(f"\n→ Total des dépenses du {date_recherche} : {total:.2f} FCFA\n")


def supprimer_depense():
    afficher_tableau()
    num = int(input("Numéro de la dépense à supprimer : "))

    if 1 <= num <= len(depenses):
        montant_supprime = depenses[num-1][1]

        # on retire le cumul mensuel
        global cumul_mensuel
        cumul_mensuel -= montant_supprime

        # On Supprime l'entrée
        depenses.pop(num-1)
        print("→ Dépense supprimée !\n")
    else:
        print("Numéro invalide.\n")


# On crée une Boucle Menu
while True:
    print("=== MENU ===")
    print("1 - Afficher le tableau")
    print("2 - Supprimer une dépense")
    print("3 - Afficher le total du mois")
    print("4 - Total d’une date précise")
    print("0 - Quitter")

    choix = input("Choisissez une option : ")

    if choix == "1":
        afficher_tableau()
    elif choix == "2":
        supprimer_depense()
    elif choix == "3":
        print(f"\nTOTAL DU MOIS : {cumul_mensuel:.2f} FCFA\n")
    elif choix == "4":
        total_par_date()
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.\n")
