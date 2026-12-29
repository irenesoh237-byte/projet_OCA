
from collections import deque


def extraire_plus_grande_composante(graphe):
    """
    Retourne le sous-graphe correspondant à la plus grande
    composante connexe.
    """

    visites = set()
    plus_grande = set()

    for depart in graphe:

        if depart in visites:
            continue

        composante = set()
        file = deque([depart])
        visites.add(depart)

        while file:
            sommet = file.popleft()
            composante.add(sommet)

            for voisin in graphe[sommet]:
                if voisin not in visites:
                    visites.add(voisin)
                    file.append(voisin)

        if len(composante) > len(plus_grande):
            plus_grande = composante

    return {
        sommet: graphe[sommet] & plus_grande
        for sommet in plus_grande
    }


def parcours_largeur(graphe, depart):
    """
    Effectue un parcours en largeur (BFS).
    Retourne les distances depuis le sommet de départ.
    """

    distances = {depart: 0}
    file = deque([depart])

    while file:

        sommet = file.popleft()

        for voisin in graphe[sommet]:

            if voisin not in distances:
                distances[voisin] = distances[sommet] + 1
                file.append(voisin)

    return distances


def calculer_diametre_exact(graphe):
    """
    Calcule exactement le diamètre de la plus grande
    composante connexe.

    Le diamètre est la plus grande distance entre deux sommets.
    """

    composante = extraire_plus_grande_composante(graphe)

    if not composante:
        return 0

    diametre = 0

    for sommet in composante:

        distances = parcours_largeur(composante, sommet)

        distance_max = max(distances.values())

        diametre = max(diametre, distance_max)

    return diametre


def calculer_borne_inferieure(graphe):
    """
    Calcule une borne inférieure du diamètre par double balayage.

    1. BFS depuis un sommet quelconque.
    2. BFS depuis le sommet le plus éloigné trouvé.
    3. La distance maximale du second BFS constitue la borne.
    """

    composante = extraire_plus_grande_composante(graphe)

    if not composante:
        return 0

    depart = next(iter(composante))

    distances1 = parcours_largeur(composante, depart)

    sommet_eloigne = max(
        distances1,
        key=distances1.get
    )

    distances2 = parcours_largeur(
        composante,
        sommet_eloigne
    )

    return max(distances2.values())
