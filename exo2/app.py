import json

#  Création de la liste de comptes C (Slide 26 et Slide 32)
    C = [
        {"nom": "compte1", "solde": 500.0},
        {"nom": "compte2", "solde": 3000.0},
        {"nom": "compte3", "solde": 850.0},
    ]

#  Fonction deposer : ajoute une somme au solde du compte c après validation (Slide 40 et Slide 41)
def deposer(c: dict, somme: float):
    # Validation du montant avec une condition if et opérateur relationnel > (Slide 34 et Slide 35)
    # Le dictionnaire c étant mutable, le passage se fait par référence (Slide 40)
    if somme > 0:
        c["solde"] += somme  # Opérateur d'affectation arithmétique (Slide 34)

    # Création du dictionnaire de retour respectant les clés demandées ("compte" et "solde") (Slide 31)
    resultat = {"compte": c["nom"], "solde": c["solde"]}
    # Encodage en JSON (Slide 33)
    return json.dumps(resultat)


#  Fonction retirer : retire une somme du solde si le montant est valide et le solde suffisant (Slide 40 et Slide 41)
def retirer(c: dict, somme: float):
    # Condition composée avec l'opérateur logique 'and' (Slide 34 et Slide 35)
    if somme > 0 and c["solde"] >= somme:
        c["solde"] -= somme  # Décrémentation du solde (Slide 34)

    # Formatage et retour en JSON (Slide 31 et Slide 33)
    resultat = {"compte": c["nom"], "solde": c["solde"]}
    return json.dumps(resultat)


# Fonction afficher : calcule le solde total de tous les comptes de la liste c (Slide 40 et Slide 41)
def afficher(c: list):
    # Initialisation de la variable accumulatrice (Slide 24)
    total = 0

    # Parcours de la liste de dictionnaires avec une boucle for (Slide 32 et Slide 38)
    for compte in c:
        total += compte["solde"]  # Accès à la valeur via la clé "solde" (Slide 31)

    # Retour du total au format JSON (Slide 33)
    return json.dumps({"total": total})


#  Fonction filtre1000 : retourne les comptes ayant un solde >= 1000 (Slide 40 et Slide 41)
def filtre1000(c: list):
    # Utilisation d'une liste compréhension avec condition (Slide 39)
    # Formate chaque compte filtré selon la structure {"compte": ..., "solde": ...} (Slide 31)
    comptes_filtres = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c
        if compte["solde"] >= 1000
    ]

    # Encodage de la liste de dictionnaires en JSON (Slide 33)
    return json.dumps(comptes_filtres)


#  Fonction trier_comptes : trie les comptes par solde décroissant et retourne un JSON (Slide 40 et Slide 41)
def trier_comptes(c: list):
    # Utilisation de sorted() avec une fonction anonyme lambda comme clé de tri (Slide 42)
    # reverse=True permet d'obtenir un ordre décroissant
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)

    # Formatage des dictionnaires pour l'export JSON (Slide 31 et Slide 39)
    resultat = [
        {"compte": compte["nom"], "solde": compte["solde"]} for compte in comptes_tries
    ]
    return json.dumps(resultat)

# Point d'entrée principal du script (Slide 55)
if __name__ == "__main__":
    # Tests des différentes fonctions (Slide 40)
    print("1. Dépôt de 500 sur compte1 :", deposer(C[0], 500))
    print("2. Retrait de 200 sur compte2 :", retirer(C[1], 200))
    print("3. Total des soldes :", afficher(C))
    print("4. Comptes avec solde >= 1000 :", filtre1000(C))
    print("5. Comptes triés par solde décroissant :", trier_comptes(C))