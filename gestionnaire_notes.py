# GESTIONNAIRE DE NOTES DE CLASSE 

# DONNEES INITIALES

modules = ['Python', 'Maths', 'Anglais']
coefficients = [3, 2, 1]

eleves = [
    ['Amina', 15, 13.5, 17],
    ['Youssef', 9, 11, 12.5],
    ['Salma', 18, 16, 14],
    ['Omar', 12, 8.5, 10],
    ['Hajar', 7, 9, 11.5],
    ['Karim', 14, 15.5, 9],
    ['Nadia', 16.5, 12, 15],
    ['Rachid', 5, 7.5, 8]
]

# SAISIE ET AJOUT DES ELEVES 

def saisir_note(message):
    """Demande une note valide comprise entre 0 et 20."""
    
    while True :
        try :
            note = float(input(message))
            
        except ValueError :
            print("Erreur : Veuillez saisir une note") 

        else : 
            if note < 0 or note > 20:
                print("Erreur : la note doit etre comprise entre 0 et 20.") 
            else :
                return note 

def ajouter_eleve(eleves):
    """Saisir les informations et ajouter un nouvel élève."""

    nom = input("Veuillez saisir le nom de l'eleve : ").strip()

    if nom == "":
        print("Erreur : le nom ne peut pas être vide.")
        return

    note_python = saisir_note("Note de Python : ")
    note_math = saisir_note("Note de Math : ")
    note_anglais = saisir_note("Note de l'Anglais : ")

    nouvel_eleve = [nom , note_python, note_math, note_anglais]
    eleves.append(nouvel_eleve)

    print("Eleve ajoute")

# FONCTIONS STATISTIQUES

def moyenne(valeurs):
    """Calcule la moyenne d'une liste de valeurs."""

    if len(valeurs) == 0:
        return 0

    resultat = sum(valeurs) / len(valeurs)
    return resultat

def minimum(valeurs):
    """Retourne la plus petite valeur d'une liste."""

    if len(valeurs) == 0:
        return 0

    return min(valeurs)

def maximum(valeurs):
    """Retourne la plus grande valeur d'une liste."""

    if len(valeurs) == 0:
        return 0

    return max(valeurs)

def ecart_type(valeurs):
    """Calcule l'écart-type d'une liste."""

    if len(valeurs) == 0:
        return 0

    moy = moyenne(valeurs)
    somme = 0

    for note in valeurs:
        somme += (note - moy) ** 2

    variance = somme / len(valeurs)

    return variance ** 0.5

def notes_du_module(eleves,indice):
    """Récupère les notes d'un module pour tous les élèves."""

    notes = []

    for eleve in eleves :
        notes.append(eleve[indice])

    return notes

def afficher_stats(eleves, modules):
    """Affiche les statistiques de chaque module."""

    if len(eleves) == 0:
        print("Aucun élève ajoute.")
        return

    for indice in range(1,len(modules)+1):
        nom_module = modules[indice - 1]
        notes = notes_du_module(eleves, indice) 

        print("\nModule :", nom_module)
        print("Moyenne :", round(moyenne(notes), 2))
        print("Minimum :", minimum(notes))
        print("Maximum :", maximum(notes))
        print("Écart-type :", round(ecart_type(notes), 2))

# MOYENNE PONDEREE ET MENTION

def moyenne_ponderee(notes,coefficients):
    """Calcule la moyenne pondérée d'un élève."""

    if len(notes) != len(coefficients) or len(coefficients) == 0:
        return 0 

    if sum(coefficients) == 0 :
        return 0
    
    somme_ponderee = 0

    for i in range(len(notes)):
        somme_ponderee += notes[i] * coefficients[i]
        
    somme_coefficients =sum(coefficients)

    return somme_ponderee / somme_coefficients
    
def mention(moyenne):
     """La mention selon la moyenne obtenue."""
     
     if moyenne >= 16 :
        return "Tres bien"
        
     elif moyenne >= 14:
        return "Bien"
        
     elif moyenne >= 12:
        return "Assez bien"
        
     elif moyenne >= 10:
        return "Passable"
        
     else:
        return "Ajourné"

def afficher_bulletin(eleves, coefficients):
    """Affiche les moyennes et les mentions"""

    if len(eleves) == 0:
        print("Aucun élève ajoute.")
        return

    for eleve in eleves:
        nom = eleve[0]
        notes = eleve[1:4]

        moy = moyenne_ponderee(notes, coefficients)
        resultat = mention(moy)

        print(nom, "|", round(moy,2), "|" , resultat)

# CLASSEMENT , RECHERCHE ET SUPPRESSION 

def classement(eleves,coefficients):
    """Classe les élèves par moyenne décroissante avec tri manuel."""

    resultat = []

    for eleve in eleves:
        nom = eleve[0]
        notes = eleve[1:4]
        moy = moyenne_ponderee(notes,coefficients)
        resultat.append([nom,moy])

# Tri par sélection

    for i in range(len(resultat)):
        indice_meilleur = i 

        for j in range(i + 1, len(resultat)):
            if resultat[j][1] > resultat[indice_meilleur][1]:
                indice_meilleur = j 

        resultat[i],resultat[indice_meilleur] = resultat[indice_meilleur],resultat[i]

    return resultat

def rechercher(eleves,nom):
    """Recherche un élève sans tenir compte des majuscules."""

    nom = nom.strip().lower()

    for eleve in eleves :
        if eleve[0].lower() == nom:
            return eleve 

    return None

def supprimer_eleve(eleves,nom):
    """Supprime un élève et retourne True si la suppression réussit."""

    nom = nom.strip().lower()

    for i in range(len(eleves)):
        if eleves[i][0].lower() == nom:
            del eleves[i]
            return True

    return False 

# STATISTIQUES DE LA CLASSE 

def statistiques_generales(eleves,coefficients):
    """Affiche la moyenne générale et le nombre de réussites."""

    if len(eleves) == 0:
        print("Aucun eleve trouve")
        return 
    
    moyennes =  []

    for eleve in eleves :
        notes = eleve[1:4]
        moy = moyenne_ponderee(notes,coefficients)
        moyennes.append(moy)

    moyenne_classe = moyenne(moyennes)
    nbr_reussites = 0 

    for moy in moyennes :
        if moy >= 10 :
            nbr_reussites += 1

    print("\nMoyenne générale de la classe :", round(moyenne_classe, 2))
    print("Nombre d'élèves ayant une moyenne supérieure ou égale à 10 :",
          nbr_reussites, "sur", len(eleves))

# COMPARAISON AVEC SORTED ET LAMBDA

def classement_sorted(resultats):
    """Trie les résultats avec sorted et une fonction lambda."""

    return sorted(resultats, key=lambda eleve: eleve[1], reverse=True)

def comparer_classements(eleves, coefficients):
    """Compare le tri manuel avec le tri intégré de Python."""

    resultat_manuel = classement(eleves, coefficients)

    resultats_non_tries = []

    for eleve in eleves:
        nom = eleve[0]
        notes = eleve[1:4]
        moy = moyenne_ponderee(notes, coefficients)
        resultats_non_tries.append([nom, moy])


    resultat_sorted = classement_sorted(resultats_non_tries)

    print("\nClassement avec le tri manuel :")
    for eleve in resultat_manuel:
        print(eleve[0], "|", round(eleve[1], 2))

    print("\nClassement avec sorted et lambda :")
    for eleve in resultat_sorted:
        print(eleve[0], "|", round(eleve[1], 2))

# HISTOGRAMME TEXTUEL 

def afficher_histogramme(eleves, coefficients):
    """Affiche un histogramme textuel des moyennes."""

    resultats = classement(eleves, coefficients)

    if len(resultats) == 0:
        print("Aucun élève dans la classe.")
        return

    for eleve in resultats:

        nom = eleve[0]
        moy = eleve[1]

        etoiles = "*" * int(moy)

        print(nom, ":", etoiles, round(moy, 2))

# TAUX DE REUSSITE 

def taux_reussite(eleves, coefficients):
    """Calcule le pourcentage des élèves ayant au moins 10."""

    if len(eleves) == 0:
        return 0

    nombre_reussites = 0

    for eleve in eleves:

        notes = eleve[1:4]
        moy = moyenne_ponderee(notes, coefficients)

        if moy >= 10:
            nombre_reussites += 1

    return nombre_reussites / len(eleves) * 100


def afficher_taux_reussite(eleves, coefficients):
    """Affiche le taux de réussite de la classe."""

    if len(eleves) == 0:
        print("Aucun élève existe.")
        return

    taux = taux_reussite(eleves, coefficients)

    print("\nTaux de réussite :", round(taux, 2), "%")

# MENU PRINCIPAL 

def afficher_menu():
    """les différentes options du programme."""

    print("\n MENU PRINCIPAL")
    print("1 / Afficher le bulletin ")
    print("2 / Statistiques par module ")
    print("3 / Afficher le classement ")
    print("4 / Ajouter un eleve ")
    print("5 / Rechercher un eleve ")
    print("6 / Supprimer un eleve ")
    print("7 / statistiques générales de la classe")
    print("8 / Afficher l'histogramme")
    print("9 / Afficher le taux de réussite")
    print("10 / Comparer les méthodes de classement")
    print("0 / Quitter ")

def menu_principal(eleves, modules , coefficients):
    """Gère les choix de l'utilisateur jusqu'à la sortie."""

    while True :
        afficher_menu()

        try:
            choix= int(input("Veuillez entrer votre choix: "))

        except ValueError:
            print("Erreur : Veuillez saisir un nombre ")
            continue

        if choix == 1:
            afficher_bulletin(eleves,coefficients)

        elif choix == 2:
            afficher_stats(eleves,modules)

        elif choix == 3:
            resultats = classement(eleves, coefficients)

            for i in range(len(resultats)):
                print(i + 1, "|", resultats[i][0], "|", round(resultats[i][1], 2))

        elif choix == 4:
            ajouter_eleve(eleves)

        elif choix == 5:
            nom = input("Nom de l'eleve a rechercher : ")
            resultat = rechercher(eleves,nom)

            if resultat is not None :
                print("L'eleve a ete bien trouve :", resultat)

            else :
                print("Eleve introuvable !")

        elif choix == 6 :
            nom = input("Nom de l'eleve a supprimer : ")
            supprime = supprimer_eleve(eleves, nom)

            if supprime:
                print("Eleve supprime avec succes")
            else:
                print("Eleve introuvable !")

        elif choix == 7 :
            statistiques_generales(eleves,coefficients)

        elif choix == 8 :
            afficher_histogramme(eleves,coefficients)

        elif choix == 9 :
            afficher_taux_reussite(eleves, coefficients)

        elif choix == 10:

            comparer_classements(eleves, coefficients)

        elif choix == 0:
            break

        else:
            print("Choix invalide. Veuillez réessayer")

# TESTS AVEC ASSERT 

# TESTS DES FONCTIONS STATISTIQUES 

assert moyenne([10, 12 , 14]) == 12 
assert minimum([5, 8, 3]) == 3
assert maximum([5, 8, 3]) == 8

# TESTS DES MOYENNES ET DES MENTIONS 

assert mention(15) == "Bien"
assert moyenne_ponderee([15, 13.5, 17], [3, 2, 1]) > 14.8

# TEST DE RECHERCHE ET DE CLASSEMENT 

assert rechercher(eleves,"AMINA") is not None 

resultats_test = classement(eleves, coefficients)

assert resultats_test[0][0] == "Salma"

# TEST DU TAUX DE REUSSITE 

assert taux_reussite(eleves, coefficients) == 75

print("Tous les tests sont réussis !")

# LANCEMENT DU PROGRAMME 

menu_principal(eleves,modules,coefficients)