# Données : (matricule, nom, prénom, note, coef)
# Création de la liste de tuples représentant les étudiants (Slide 26 et Slide 28)
    students = [
        (1000, "JOHN", "DOE", 14, 5),
        (2000, "BOB", "CARLTON", 7, 1),
        (3000, "RAYANE", "SMITH", 13, 3),
    ]

# Définition de la fonction B avec typage des paramètres et du retour (Slide 40 et Slide 41)
# Prend une moyenne de type float et retourne un booléen (True si admis, False sinon)
def B(moyenne: float) -> bool:
    # Utilisation d'une condition if / else et d'un opérateur relationnel (Slide 34 et Slide 35)
    # Aucun print() dans cette fonction conformément à la consigne
    if moyenne >= 10:
        return True  # Booléen en majuscule (Slide 24)
    else:
        return False


# Définition de la fonction A prenant une liste en paramètre (Slide 40 et Slide 41)
def A(students: list):
    # Initialisation d'une liste vide pour stocker les dictionnaires de résultats (Slide 26)
    resultats = []

    # Boucle for pour parcourir chaque tuple de la liste students (Slide 28 et Slide 38)
    for etudiant in students:
        # Accès aux éléments du tuple par leur index (Slide 28)
        matricule = etudiant[0]
        note1 = etudiant[3]
        note2 = etudiant[4]

        # Calcul de la moyenne avec les opérateurs arithmétiques (Slide 34)
        moyenne = (note1 + note2) / 2

        # Appel de la fonction B et utilisation d'une condition if / else (Slide 35 et Slide 40)
        if B(moyenne):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        # Création d'un dictionnaire (paire clé: valeur) et ajout à la liste avec append() (Slide 27 et Slide 31)
        resultats.append({"mat": matricule, "result": statut})

    # Transformation de la liste de dictionnaires en chaîne JSON via json.dumps() (Slide 33)
    return json.dumps(resultats)


# Définition de la fonction C qui appelle B et affiche les résultats avec print() (Slide 40)
def C(students: list):
    # Boucle for sur la liste des étudiants (Slide 38)
    for etudiant in students:
        # Extraction des valeurs du tuple par indexation (Slide 28)
        matricule = etudiant[0]
        moyenne = (etudiant[3] + etudiant[4]) / 2

        # Appel de la fonction B et affichage formaté via print() (Slide 35 et Slide 40)
        if B(moyenne):
            print(f"{matricule}: | ADMIS")
        else:
            print(f"{matricule}: | AJOURNE")

if __name__ == "__main__":
# Appel de A
print(A(students))

# Appel de C
C(students)