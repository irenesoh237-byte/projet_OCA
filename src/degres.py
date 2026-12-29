
from collections import Counter


def calculer_distribution_degres(graphe):
    """
    Calcule la distribution des degrés du graphe.

    Retourne un dictionnaire :
    degré -> nombre de sommets ayant ce degré.
    """

    degres = [
        len(voisins)
        for voisins in graphe.values()
    ]

    return dict(sorted(Counter(degres).items()))


def calculer_frequences_degres(graphe):
    """
    Calcule la fréquence relative de chaque degré.

    Retourne un dictionnaire :
    degré -> fréquence relative.
    """

    nombre_sommets = len(graphe)

    if nombre_sommets == 0:
        return {}

    distribution = calculer_distribution_degres(graphe)

    return {
        degre: nombre / nombre_sommets
        for degre, nombre in distribution.items()
    }
