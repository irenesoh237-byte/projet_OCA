
def calculer_parametres(graphe):
    """
    Calcule les paramètres fondamentaux d'un graphe non orienté.

    Paramètre :
        graphe : dictionnaire associant chaque sommet à l'ensemble
                 de ses voisins.

    Retour :
        Un dictionnaire contenant :
        - nombre_sommets
        - nombre_aretes
        - degre_maximal
        - degre_moyen
    """

    # Nombre de sommets
    nombre_sommets = len(graphe)

    # Somme des degrés de tous les sommets
    somme_degres = sum(
        len(voisins)
        for voisins in graphe.values()
    )

    # Chaque arête est comptée deux fois dans la somme des degrés
    nombre_aretes = somme_degres // 2

    # Degré maximal
    degre_maximal = max(
        (len(voisins) for voisins in graphe.values()),
        default=0
    )

    # Degré moyen
    if nombre_sommets == 0:
        degre_moyen = 0.0
    else:
        degre_moyen = somme_degres / nombre_sommets

    return {
        "nombre_sommets": nombre_sommets,
        "nombre_aretes": nombre_aretes,
        "degre_maximal": degre_maximal,
        "degre_moyen": degre_moyen
    }
